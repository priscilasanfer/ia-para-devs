# Módulo 3 — Deploy RAG como API na AWS

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- Como converter um notebook Jupyter em um script Python pronto para produção
- Como organizar o código RAG em funções reutilizáveis
- Como criar a `lambda_handler` — o ponto de entrada da AWS Lambda
- Como containerizar a aplicação com **Docker**
- Como subir a imagem para o **AWS ECR**
- Como criar e configurar uma **AWS Lambda** a partir de uma imagem Docker
- Como expor a Lambda como uma API HTTP usando um **Application Load Balancer (ALB)**

---

## Arquitetura do deploy

```
Aplicação (mobile/web/outro serviço)
         │
         │  HTTP POST {"question": "..."}
         ▼
  Application Load Balancer (ALB)
         │  porta 80 → Target Group
         ▼
    AWS Lambda Function
    ┌───────────────────────────────────┐
    │  lambda_handler(event, context)   │
    │       │                           │
    │  load_data() → Retriever          │
    │       │                           │
    │  ask(question, llm)               │
    │   ├─ get_relevant_documents()     │
    │   └─ RunnableSequence.invoke()    │
    │       │                           │
    │  {"statusCode": 200, "body": ...} │
    └───────────────────────────────────┘
         │
         ▼
    OpenAI API (externo)
```

**Por que usar Lambda + ALB e não um servidor tradicional?**

O AWS Lambda é **serverless** — você não precisa provisionar, gerenciar ou escalar servidores. Você só paga pelo tempo de execução de cada chamada. Para uma API de RAG que recebe chamadas esporádicas, isso é muito mais econômico e simples do que manter uma instância EC2 ligada continuamente.

O ALB (Application Load Balancer) serve como a porta de entrada HTTP pública, recebendo as requisições e encaminhando ao Lambda.

---

## Free Tier da AWS (importante antes de começar)

| Serviço | Limite gratuito |
|---|---|
| **Lambda** | 1 milhão de requests/mês + 400.000 GB-segundo de compute/mês |
| **ECR** | 500 MB de armazenamento/mês |
| **ALB** | 750 horas/mês por 12 meses (novas contas) |

> **Atenção:** delete os serviços criados após os testes para evitar cobranças. O ALB, em especial, começa a cobrar após o free tier.

**Pré-requisitos:**
- Conta na [AWS](https://aws.amazon.com) (requer cartão de crédito, mas não cobra no free tier)
- [Docker Desktop](https://docker.com) instalado e com conta criada (gratuito)
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) instalado

---

## Estrutura de arquivos

```
deploy_rag/
├── simple_rag.py        ← código principal (convertido do notebook)
├── requirements.txt     ← dependências Python
├── Dockerfile           ← instruções para o container
└── documento.pdf        ← PDF que o RAG vai usar como base
```

---

## 1. Converter o notebook em script Python

```bash
jupyter nbconvert --to python --no-prompt solução_rag.ipynb
```

O comando gera um arquivo `.py` a partir do notebook `.ipynb`. Após a conversão, renomeie para `simple_rag.py`.

---

## 2. Organizar o código em funções

O código do notebook precisa ser reorganizado em funções para funcionar como Lambda. A estrutura fica:

```python
import os
import json
from langchain.text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence

# A chave de API vem da variável de ambiente (configurada no Lambda)
os.environ["OPENAI_API_KEY"] = os.environ.get("OPENAI_API_KEY")

embeddings_model = OpenAIEmbeddings()
llm = ChatOpenAI(model_name="gpt-3.5-turbo", max_tokens=500)


def load_data():
    """Carrega o PDF, divide em chunks e retorna o retriever."""
    loader = PyPDFLoader("documento.pdf", extract_images=False)
    pages = loader.load_and_split()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=4000,
        chunk_overlap=20,
        length_function=len,
        add_start_index=True
    )
    chunks = text_splitter.split_documents(pages)

    # Sem persist_directory: o VectorDB fica em memória (não persiste em disco)
    vector_db = Chroma.from_documents(chunks, embeddings_model)
    retriever = vector_db.as_retriever(search_kwargs={"k": 3})

    return retriever


def get_relevant_documents(question: str):
    """Recupera os chunks relevantes para a pergunta."""
    retriever = load_data()
    context = retriever.invoke(question)
    return context


def ask(question: str, llm) -> str:
    """Monta o prompt, executa a chain e retorna a resposta."""
    template = """Você é um especialista em legislação e tecnologia.
    Responda a pergunta abaixo utilizando o contexto informado.

    Contexto: {context}
    Pergunta: {question}"""

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=template
    )

    sequence = RunnableSequence(prompt, llm)
    context = get_relevant_documents(question)
    response = sequence.invoke({"context": context, "question": question})

    return response


def lambda_handler(event, context):
    """Ponto de entrada da AWS Lambda."""
    body = json.loads(event.get("body"))
    query = body.get("question")

    response = ask(query, llm).content

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "message": "Tarefa concluída",
            "details": response
        })
    }
```

### Por que cada função?

**`load_data()`** — isola o carregamento e indexação do documento. Pode ser chamada independentemente e reutilizada.

**`get_relevant_documents()`** — isola a busca semântica. Retorna os chunks relevantes antes de montar o prompt.

**`ask()`** — recebe a pergunta e o LLM, monta o prompt e executa a chain. Recebe o LLM como parâmetro para facilitar testes.

**`lambda_handler(event, context)`** — é a função especial reconhecida pela AWS Lambda como ponto de entrada. Quando a Lambda é invocada, ela chama exatamente essa função.

### Por que `event.get("body")` e não `event.get("question")`?

Quando o Lambda é chamado pelo ALB (via HTTP), o request chega encapsulado num objeto JSON onde o payload enviado pelo cliente fica dentro da chave `"body"` (como string). Para o teste direto no console da Lambda, o evento vem diferente (sem o `"body"`). O `json.loads` desserializa a string do body para obter o dicionário com a `"question"`.

### Por que `os.environ.get("OPENAI_API_KEY")` e não a chave direta?

Em produção, nunca se coloca credenciais diretamente no código — o código vai para um repositório e potencialmente para uma imagem Docker pública. A chave é configurada como **variável de ambiente** diretamente no painel do Lambda, mantendo o código seguro.

---

## 3. Criar o `requirements.txt`

```txt
langchain
langchain-text-splitters
langchain-openai
langchain-community
langchain-core
chromadb
pypdf
```

> **Atenção:** use traço (`-`) nos nomes, não underline (`_`), pois é o formato que o `pip install` aceita.

---

## 4. Criar o `Dockerfile`

```dockerfile
# Imagem base da AWS para Lambda com Python 3.12
FROM public.ecr.aws/lambda/python:3.12

# Instalar dependências de compilação necessárias
RUN microdnf update -y && microdnf install -y gcc-c++ make

# Copiar e instalar as dependências Python
COPY requirements.txt ${LAMBDA_TASK_ROOT}/
RUN pip install -r requirements.txt

# Copiar o arquivo PDF (base de conhecimento do RAG)
COPY documento.pdf ${LAMBDA_TASK_ROOT}/documento.pdf

# Copiar o código da função
COPY simple_rag.py ${LAMBDA_TASK_ROOT}/
RUN chmod +x simple_rag.py

# Definir o entrypoint: arquivo.função_handler
CMD ["simple_rag.lambda_handler"]
```

**Explicação de cada instrução:**

| Instrução | O que faz |
|---|---|
| `FROM public.ecr.aws/lambda/python:3.12` | Usa a imagem oficial da AWS para Lambda em Python 3.12 — já vem configurada para rodar como Lambda |
| `RUN microdnf install -y gcc-c++ make` | Instala compiladores necessários para algumas libs Python (como `chromadb`) que têm extensões em C |
| `COPY requirements.txt ${LAMBDA_TASK_ROOT}/` | Copia o arquivo de dependências para o diretório raiz do Lambda (`/var/task`) |
| `RUN pip install -r requirements.txt` | Instala todas as libs dentro da imagem |
| `COPY documento.pdf ...` | Copia o PDF para dentro do container — o Lambda precisa ter acesso ao arquivo em tempo de execução |
| `COPY simple_rag.py ...` | Copia o código principal |
| `RUN chmod +x simple_rag.py` | Garante permissão de execução |
| `CMD ["simple_rag.lambda_handler"]` | Diz ao Lambda qual função executar quando for invocado |

**Por que `--platform linux/x86_64` no build?**

O Lambda roda em Linux x86_64. Se você buildar a imagem num Mac com chip M1/M2 (ARM), a imagem terá arquitetura `arm64` por padrão e não vai funcionar no Lambda. O parâmetro `--platform` força a arquitetura correta independente da sua máquina.

---

## 5. Buildar a imagem Docker

```bash
docker build --platform linux/x86_64 -t simple_rag .
```

Acompanhe a instalação das libs no output. Ao final, a imagem aparece no Docker Desktop.

---

## 6. Configurar o AWS CLI

### Instalar o AWS CLI

Siga as instruções para seu SO: [docs.aws.amazon.com/cli](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)

```bash
# Verificar instalação
aws --version
```

### Criar credenciais na AWS (IAM)

1. Acesse **AWS Console → IAM → Users → seu usuário → Security Credentials**
2. Clique em **Create Access Key**
3. Selecione **Command Line Interface (CLI)**
4. Copie o **Access Key ID** e o **Secret Access Key** (você não verá o Secret novamente)

### Configurar o CLI

```bash
aws configure
```

Preencha:
- `AWS Access Key ID`: cole o Access Key ID
- `AWS Secret Access Key`: cole o Secret Access Key
- `Default region name`: `us-east-2` (Ohio) ou `sa-east-1` (São Paulo)
- `Default output format`: deixe em branco e dê Enter

> **Importante:** use a mesma região em todos os serviços (ECR, Lambda, ALB). Regiões diferentes não se enxergam.

---

## 7. Criar repositório no AWS ECR e fazer push da imagem

### Criar o repositório

1. **AWS Console → ECR → Create Repository**
2. Nome: `simple_rag`
3. Encryption: `AES256` (padrão)
4. Crie o repositório

### Push da imagem (via View Push Commands)

No repositório criado, clique em **View Push Commands**. A AWS gera os comandos personalizados com o ID da sua conta. Execute-os na ordem:

**Passo 1 — Autenticar o Docker no ECR:**
```bash
aws ecr get-login-password --region us-east-2 | \
  docker login --username AWS --password-stdin \
  <aws_account_id>.dkr.ecr.us-east-2.amazonaws.com
```

**Passo 2 — Build (já fizemos, pode pular)**

**Passo 3 — Criar tag apontando para o ECR:**
```bash
docker tag simple_rag:latest \
  <aws_account_id>.dkr.ecr.us-east-2.amazonaws.com/simple_rag:latest
```

**Passo 4 — Push:**
```bash
docker push <aws_account_id>.dkr.ecr.us-east-2.amazonaws.com/simple_rag:latest
```

Após o push, a imagem aparece no repositório ECR com a tag `latest`.

---

## 8. Criar a Lambda Function

1. **AWS Console → Lambda → Create Function**
2. Selecione **Container image**
3. Nome: `simple_rag`
4. Em **Container image URI**, clique em **Browse image** e selecione `simple_rag:latest`
5. Arquitetura: **x86_64** (mesma usada no build)
6. Clique em **Create Function**

### Configurações após criar

**Timeout (General Configuration):**
- Padrão: 3 segundos — insuficiente para o RAG (que faz embedding + busca + chamada à OpenAI)
- Altere para: **10 minutos** (600 segundos)
- Clique em **Save**

**Variável de ambiente (Environment Variables):**
- Vá em **Configuration → Environment Variables → Edit → Add environment variable**
- Key: `OPENAI_API_KEY`
- Value: sua chave da OpenAI (gerada em [platform.openai.com/api-keys](https://platform.openai.com/api-keys))
- Clique em **Save**

### Testar a Lambda (sem ALB)

1. Vá em **Test → Create new test event**
2. Nome: `testeCerto`
3. Payload:
```json
{
  "question": "Quais os riscos da legislação para a minha empresa?"
}
```
4. Clique em **Test**

Se o resultado mostrar `"statusCode": 200` e a resposta do RAG em `"details"`, a Lambda está funcionando.

---

## 9. Expor como API com Application Load Balancer (ALB)

### Criar o Target Group (grupo que aponta para a Lambda)

1. **EC2 → Target Groups → Create Target Group**
2. Target type: **Lambda function**
3. Nome: `target-simple-rag`
4. Selecione a Lambda `simple_rag` → versão `$LATEST`
5. Clique em **Create Target Group**

### Criar o Load Balancer

1. **EC2 → Load Balancers → Create Load Balancer → Application Load Balancer**
2. Nome: `simple-rag-alb`
3. Scheme: **Internet-facing**
4. IP address type: **IPv4**
5. Selecione todas as **Availability Zones** disponíveis
6. Security Group: use o `default`
7. Listener: porta **80**, protocolo **HTTP**
8. Default action: selecione o Target Group `target-simple-rag`
9. Clique em **Create Load Balancer**

### Verificar o Security Group

1. Clique no ALB criado → **Security**
2. Clique no Security Group → **Inbound Rules**
3. Garanta que existe uma regra permitindo **HTTP (porta 80) de qualquer IP (0.0.0.0/0)**

---

## 10. Chamar a API

Após o ALB estar ativo (pode levar 2-3 minutos), copie o **DNS name** do Load Balancer e faça a chamada:

```bash
curl -X POST http://<dns_do_alb>/ \
  -H "Content-Type: application/json" \
  -d '{"question": "Quais os riscos da legislação para a minha empresa?"}'
```

**Resposta esperada:**
```json
{
  "message": "Tarefa concluída",
  "details": "Com base no Marco Legal de IA, os principais riscos para empresas são..."
}
```

---

## Fluxo completo resumido

```
1. Código organizado em funções (simple_rag.py)
        │
2. requirements.txt + Dockerfile criados
        │
3. docker build --platform linux/x86_64 -t simple_rag .
        │
4. aws configure (credenciais IAM)
        │
5. ECR: criar repositório → autenticar → tag → push
        │
6. Lambda: criar função com a imagem ECR
   ├── timeout: 10 min
   └── env var: OPENAI_API_KEY
        │
7. ALB: Target Group (Lambda) → Load Balancer (HTTP 80)
        │
8. curl POST → ALB DNS → Lambda → OpenAI → resposta JSON
```

---

## Atualizar o deploy após mudanças no código

Sempre que alterar o código, refaça o ciclo:

```bash
# 1. Rebuild da imagem
docker build --platform linux/x86_64 -t simple_rag .

# 2. Retag para o ECR
docker tag simple_rag:latest \
  <aws_account_id>.dkr.ecr.us-east-2.amazonaws.com/simple_rag:latest

# 3. Push para o ECR
docker push <aws_account_id>.dkr.ecr.us-east-2.amazonaws.com/simple_rag:latest

# 4. No console da Lambda: clique em "Deploy new image" e selecione latest
```

---

## Limpeza dos recursos (evitar cobranças)

Após finalizar os testes, delete na ordem:

1. **ALB** → EC2 → Load Balancers → Delete
2. **Target Group** → EC2 → Target Groups → Delete
3. **Lambda** → Lambda → Functions → Delete
4. **ECR** → ECR → Repositories → Delete (marque "Delete all images")
5. **Access Key IAM** → IAM → Users → Security Credentials → Delete
