# Módulo 3 — RAG para Code Review

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- Como aplicar RAG em código-fonte (não apenas PDFs)
- Como clonar e carregar repositórios Git como base de conhecimento
- Como usar parsers específicos para linguagens de programação
- Como configurar o Retriever com o algoritmo **MMR**
- Como construir um prompt estruturado com `ChatPromptTemplate`
- Como usar `RetrievalChain` e `create_stuff_documents_chain`
- Quais são os **desafios e limitações reais** de uma arquitetura RAG

---

## Contexto da aula

Na aula anterior, o RAG foi aplicado a um documento PDF. Aqui, a mesma arquitetura é reutilizada com uma fonte diferente: **código-fonte Python** de um repositório GitHub (no exemplo, o próprio repositório da biblioteca LangChain). O objetivo é criar um assistente capaz de **revisar código e sugerir melhorias** com base nos arquivos do projeto.

---

## Bibliotecas utilizadas

### Instalação

```bash
pip install notebook langchain langchain-community langchain-openai langchain-chroma gitpython
```

### Imports completos

```python
from langchain_community.document_loaders.generic import GenericLoader
from langchain_community.document_loaders.parsers import LanguageParser
from langchain.text_splitters import RecursiveCharacterTextSplitter, Language
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains.question_answering import load_qa_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
import os
import git
```

**Novidades em relação ao módulo de PDF:**

| Import | Por que é diferente |
|---|---|
| `GenericLoader` | Carrega arquivos de qualquer tipo do sistema de arquivos (não só PDF) |
| `LanguageParser` | Parser especializado em código-fonte — entende estruturas de linguagens de programação |
| `Language` (text splitter) | Divide código respeitando a sintaxe da linguagem (funções, classes, blocos) |
| `ChatPromptTemplate` | Permite criar prompts estruturados com papéis: System, User e Assistant |
| `create_retrieval_chain` | Cadeia completa que une retriever + LLM em um único fluxo |
| `create_stuff_documents_chain` | Compila os documentos relevantes e os injeta no prompt |
| `git` | Biblioteca Python para clonar repositórios diretamente no código |

---

## Passo a passo da solução

### 1. Clonar o repositório

```python
repo_path = "./teste_repo"

repo = git.Repo.clone_from(
    "https://github.com/langchain-ai/langchain",
    to_path=repo_path
)
```

**Por que usar `git.Repo.clone_from`?**

Ao invés de baixar manualmente um arquivo PDF, aqui o código-fonte é obtido diretamente do GitHub. A biblioteca `gitpython` expõe a funcionalidade do Git como API Python, permitindo automação do processo de coleta da base de conhecimento.

> Esse passo pode demorar alguns minutos dependendo do tamanho do repositório.

---

### 2. Carregar os arquivos Python

```python
loader = GenericLoader.from_filesystem(
    path=repo_path + "/libs/core/langchain_core",
    glob="**/*",
    suffixes=[".py"],
    exclude=lambda path: not open(path, encoding="utf-8", errors="ignore").read(),
    parser=LanguageParser(
        language=Language.PYTHON,
        parser_threshold=500
    )
)

documents = loader.load()
print(len(documents))
```

**Parâmetros explicados:**

| Parâmetro | O que faz |
|---|---|
| `path` | Diretório raiz onde os arquivos estão |
| `glob="**/*"` | Padrão de busca recursiva — pega todos os arquivos dentro da pasta e subpastas |
| `suffixes=[".py"]` | Filtra apenas arquivos Python |
| `exclude=...` | Exclui arquivos que não estão no padrão UTF-8 (evita erros de encoding) |
| `parser=LanguageParser(...)` | Usa um parser que entende a estrutura do código |
| `language=Language.PYTHON` | Informa ao parser que os arquivos são Python |
| `parser_threshold=500` | Tamanho mínimo (em caracteres) para um arquivo ser considerado válido e incluído |

**Por que usar `LanguageParser` em vez de `PyPDFLoader`?**

O `LanguageParser` entende a estrutura do código — ele consegue identificar funções, classes e blocos lógicos como unidades semânticas. Isso produz chunks mais coerentes do que um simples corte por número de caracteres.

---

### 3. Dividir em chunks

```python
python_splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=2000,
    chunk_overlap=200
)

chunks = python_splitter.split_documents(documents)
print(len(chunks))
```

**Por que `chunk_size=2000` e não 4000 como no PDF?**

O chunk ideal varia de acordo com o tipo de documento:

| Tipo de documento | Chunk Size sugerido | Motivo |
|---|---|---|
| Documento legal (ex: lei) | 2000–4000 tokens | Parágrafos e artigos são longos |
| FAQ | 500–1000 tokens | Perguntas e respostas são curtas |
| Código-fonte | 1000–2000 tokens | Funções e classes têm tamanho médio |

Com 410 arquivos Python, usando `chunk_size=2000` e `chunk_overlap=200`, o resultado foi **1.278 chunks**.

**Por que `chunk_overlap=200` (antes era 20)?**

Em código, o contexto entre trechos adjacentes é ainda mais crítico do que em texto prosa. Um overlap maior (200 tokens) garante que o início de uma função ou classe não fique completamente desconectado do trecho anterior.

---

### 4. Criar o VectorDB e o Retriever

```python
os.environ["OPENAI_API_KEY"] = "sua-chave-aqui"

db = Chroma.from_documents(
    documents=chunks,
    embedding=OpenAIEmbeddings(disallowed_special=())
)

retriever = db.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 8}
)
```

**Parâmetros novos em relação ao módulo de PDF:**

**`disallowed_special=()`**

Por padrão, o modelo de embeddings da OpenAI bloqueia certos tokens especiais que aparecem frequentemente em código (como `<|endoftext|>`). Passar `disallowed_special=()` desativa essa restrição, permitindo que o código-fonte seja vetorizado sem erros.

**`search_type="mmr"` — O que é MMR?**

**MMR** significa **Maximal Marginal Relevance** (Relevância Marginal Máxima). É um algoritmo de busca que equilibra dois critérios ao selecionar documentos:

1. **Relevância** — o documento deve ser similar à pergunta feita
2. **Diversidade** — os documentos retornados não devem ser muito similares entre si

Sem MMR (busca por similaridade pura), os `k` documentos retornados podem ser praticamente idênticos — trechos repetidos do mesmo arquivo, por exemplo. Com MMR, o sistema garante que os documentos retornados cobrem perspectivas diferentes, produzindo um contexto mais rico para o LLM.

**`k=8` — Por que 8 e não 3 como no PDF?**

No módulo anterior, o `chunk_size` era 4000 tokens e `k=3` (3 chunks × 4000 tokens = ~12.000 tokens de contexto). Aqui, o `chunk_size` é 2000 e `k=8` (8 × 2000 = ~16.000 tokens). A ideia é manter uma quantidade de contexto similar, compensando o chunk menor com mais documentos.

---

### 5. Construir o prompt com `ChatPromptTemplate`

```python
llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    max_tokens=1000
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """Você é um revisor de código experiente.
        Forneça informações detalhadas sobre a revisão do código
        e sugestões de melhorias. Baseado no contexto fornecido abaixo.
        \nContexto: {context}"""
    ),
    (
        "user",
        "{input}"
    )
])
```

**O que é `ChatPromptTemplate`?**

É uma forma estruturada de criar prompts para modelos de chat. Diferente de um prompt simples (texto puro), o `ChatPromptTemplate` organiza a conversa em **papéis (roles)**:

| Role | Função |
|---|---|
| `system` | Instrução permanente para o modelo — define o comportamento, o "personagem" e o contexto |
| `user` | Mensagem enviada pelo usuário (a pergunta) |
| `assistant` | Resposta anterior do modelo (usado em conversas com histórico) |

**Por que usar `system` em vez de colocar tudo na mensagem do usuário?**

O papel `system` tem peso diferente no modelo. Instruções no `system` são tratadas como regras de comportamento persistentes — o modelo as segue com mais consistência do que instruções misturadas ao texto do usuário.

**`{context}` e `{input}` são placeholders** que serão preenchidos automaticamente pela chain:
- `{context}` recebe os documentos relevantes recuperados pelo retriever
- `{input}` recebe a pergunta do usuário

---

### 6. Construir as chains

```python
document_chain = create_stuff_documents_chain(llm, prompt)

retrieval_chain = create_retrieval_chain(retriever, document_chain)
```

**`create_stuff_documents_chain`**

Pega uma lista de documentos e os "empurra" (stuff) diretamente no placeholder `{context}` do prompt. É a estratégia mais simples para injetar contexto.

**`create_retrieval_chain`**

Combina o retriever com a document chain em um único fluxo. Quando invocado com uma pergunta:
1. O retriever busca os chunks relevantes
2. Os chunks são injetados no `{context}` do prompt
3. O LLM gera a resposta

**Diferença em relação ao módulo anterior (`load_qa_chain`):**

| Abordagem anterior | Nova abordagem |
|---|---|
| `load_qa_chain` + chamada manual | `create_retrieval_chain` — fluxo completo numa só chain |
| Retriever e chain separados | Retriever e chain integrados |
| Prompt padrão do LangChain | Prompt customizado via `ChatPromptTemplate` |

---

### 7. Executar a consulta

```python
response = retrieval_chain.invoke({"input": "Você pode revisar e sugerir melhorias para o código de enable_binding?"})

print(response["answer"])
```

O `.invoke()` recebe um dicionário com a chave `"input"` contendo a pergunta. A resposta completa inclui os documentos utilizados e o texto gerado pelo LLM — use `["answer"]` para pegar apenas o texto da resposta.

---

## Desafios e Limitações do RAG

Esta aula traz uma análise honesta dos problemas da arquitetura RAG simples.

### 1. Dilema Chunk Size × Top K

Não existe um valor ideal universal. A relação é:

```
Chunk muito grande → difícil encontrar o chunk relevante
Chunk muito pequeno → precisa de muitos chunks (Top K alto) para cobrir o contexto
```

| Cenário | Consequência |
|---|---|
| Chunk de 4000 tokens, k=3 | 3 chunks enormes — retriever pega "tudo ou nada" |
| Chunk de 200 tokens, k=3 | Contexto insuficiente — resposta incompleta |
| Chunk de 200 tokens, k=30 | Muito contexto → aumenta custo e pode confundir o LLM |

**Como descobrir o valor ideal?** Através de testes empíricos com sua base de dados específica. Não há fórmula mágica — o ajuste depende do tipo, tamanho e estrutura dos seus documentos.

---

### 2. Problema do Conhecimento de Mundo

Quando o RAG envia chunks relevantes ao LLM, o modelo tende a "focar" naquele contexto — ignorando seu conhecimento geral. Isso é bom quando você quer respostas baseadas nos seus documentos, mas problemático quando:

- A pergunta não tem correspondência na base de dados
- O retriever traz chunks irrelevantes por falta de similaridade real

**Exemplo metafórico da aula:**

> Base de conhecimento: livros do Harry Potter
> Pergunta: "Quantas cabeças tem um cachorro?"
>
> O retriever encontra trechos sobre cachorros no livro (onde o cachorro Fofo tem 3 cabeças) e o LLM responde "3 cabeças" — errado para o mundo real.

---

### 3. Perda de Informação em Múltiplas Etapas

A arquitetura RAG tem vários pontos onde informação pode ser perdida:

```
Documento original
      ↓ PERDA: chunking mal calibrado pode cortar conteúdo relevante
   Chunks
      ↓ PERDA: embedding pode não capturar bem o sentido semântico
   VectorDB
      ↓ PERDA: retriever pode não encontrar os chunks certos (Top K limitado)
   Chunks relevantes
      ↓ PERDA: LLM pode gerar resposta genérica ignorando parte do contexto
   Resposta final
```

Cada etapa introduz uma chance de degradar a qualidade da resposta.

---

### Resumo dos problemas e status de solução

| Problema | Gravidade | Existem soluções? |
|---|---|---|
| Chunk Size / Top K sem regra ideal | Alta | Sim — arquiteturas avançadas de RAG |
| Conhecimento de mundo distorcido | Média | Parcial — com prompt engineering |
| Perda de informação em cascata | Alta | Sim — RAG hierárquico, re-ranking, etc. |

---

## Comparativo: RAG PDF vs RAG Code

| Aspecto | RAG PDF | RAG Code |
|---|---|---|
| Loader | `PyPDFLoader` | `GenericLoader` + `LanguageParser` |
| Chunk Size | 4000 tokens | 2000 tokens |
| Chunk Overlap | 20 tokens | 200 tokens |
| Top K | 3 | 8 |
| Search Type | Similaridade simples | MMR (diversidade + relevância) |
| Chain | `load_qa_chain` | `create_retrieval_chain` + `create_stuff_documents_chain` |
| Prompt | Padrão | Custom via `ChatPromptTemplate` |
| Fonte dos dados | Arquivo local (.pdf) | Repositório GitHub (via git clone) |

---

## Próximos passos no módulo

- Arquiteturas mais robustas de RAG para resolver as limitações discutidas
- Novos métodos e abordagens que estão surgindo na comunidade
- Casos de uso com outras fontes de dados

---

## Dica prática

Ao construir seu próprio RAG para código:

1. **Comece com `chunk_size=2000` e `k=5`** como ponto de partida
2. **Use MMR** como `search_type` para garantir diversidade nos chunks retornados
3. **Teste com perguntas reais** do seu domínio e ajuste `chunk_size` e `k` observando a qualidade das respostas
4. **Use `system` no prompt** para dar um papel específico ao LLM (ex: "você é um especialista em Python focado em clean code")
5. **Monitore o custo** — com `k=8` e chunks de 2000 tokens, cada pergunta envia ~16.000 tokens de contexto ao modelo
