# Fine-Tuning de LLMs com Amazon Bedrock

## Aula 01 - Introdução ao Bedrock
- Model Access
- Foundation Models
- Playground
- Regiões da AWS

## Aula 02 - Fine-Tuning no Bedrock
- Custom Models
- Dataset JSONL
- Amazon S3
- Fine-Tuning Job

## Aula 03 - Provisioned Throughput
- Disponibilizando o modelo
- Testando no Playground
- Custos
- Limpeza dos recursos


# Aula 01 - Visão Geral do Amazon Bedrock

## Objetivo

Realizar a configuração inicial do Amazon Bedrock e conhecer as principais áreas da plataforma.

---

### 1. Solicitar acesso ao Bedrock

Antes de utilizar os modelos, é necessário habilitar o acesso.

### Passos

1. Abrir a documentação indicada pela AWS.
2. Ir em **Manage Model Access**.
3. Selecionar **Enable All Models**.
4. Informar:

* Segmento: **Software as Services**
* Tipo de usuários: **Internal Employees**
* Site da empresa
* Caso de uso:

```text
Use LLMs to evaluate hate speech in social media comments
```

5. Avançar (`Next`) até concluir a solicitação.

---

### 2. Entender os provedores de modelos

Existem dois tipos de modelos disponíveis:

### Modelos da Amazon

* Liberação praticamente imediata.
* Serão os modelos utilizados durante o curso.

Exemplos:

* Amazon Titan Text Express

### Modelos de terceiros

Necessitam aprovação adicional.

Exemplos:

* Anthropic
* Cohere
* AI21 Labs
* Meta (Llama)
* Mistral
* Stability AI

Status comum:

* Available to Request
* In Progress
* Granted

---

### 3. Alterar a região da AWS

Em São Paulo (`sa-east-1`) não há suporte para Fine-Tuning.

Alterar a região para:

```text
US East (N. Virginia)
us-east-1
```

---

### 4. Verificar o acesso aos modelos

No menu lateral:

```text
Bedrock
└── Model Access
```

Verificar quais modelos possuem acesso.

Caso necessário:

1. Clicar em **Modify Access**.
2. Selecionar os modelos desejados.
3. Informar:

* Nome
* E-mail
* Empresa

4. Enviar a solicitação.

### Recomendação do curso

Utilizar inicialmente apenas os modelos da Amazon, pois possuem aprovação mais rápida.

---

### 5. Principais áreas do Bedrock

### Foundation Models

Lista dos modelos disponíveis para utilização.

---

### Custom Models

Área destinada à criação e treinamento de modelos customizados.

> Será utilizada nas próximas aulas.

---

### Playground

Ambiente para testar prompts e interagir com os modelos.

Semelhante ao Playground da OpenAI.

---

### 6. Testando um modelo

Ir em:

```text
Playground
└── Text
```

Selecionar:

```text
Amazon Titan Text Express
```

Exemplo de prompt:

```text
Qual é a capital do Brasil?
```

---

### 7. Configurações disponíveis

O Playground possui configurações comuns aos LLMs:

* Temperature
* Max Length / Max Tokens
* Stop Sequences
* Guardrails

---

### 8. Modos de interação

### Text Completion

Geração de texto baseada em um prompt.

### Chat

Interação em formato de perguntas e respostas.

---

### Pontos importantes

* O curso utilizará principalmente os modelos proprietários da Amazon.
* Alguns modelos de terceiros exigem aprovação manual.
* Para Fine-Tuning, utilizar a região **us-east-1**.
* O Playground do Bedrock é semelhante ao Playground da OpenAI.
* A área de **Custom Models** será utilizada nas próximas aulas.


# Aula 02 - Fine-Tuning de modelos no Amazon Bedrock

## Objetivo

Criar um modelo customizado utilizando Fine-Tuning no Amazon Bedrock.

---

### Visão geral

Dentro de:

```text
Bedrock
└── Custom Models
```

Existem duas opções:

### Create Fine-Tuning Job

Utilizada para especializar um modelo já existente.

> Opção utilizada no curso.

---

### Create Continued Pre-Training Job

Permite continuar o treinamento do modelo.

Características:

* Mais caro.
* Voltado para casos avançados.
* Aproxima-se da criação de um modelo próprio.

---

### Criando um Fine-Tuning Job

Entrar em:

```text
Custom Models
└── Create Fine-Tuning Job
```

### Modelo utilizado

```text
Amazon Titan Text G1 Express
```

---

### Nome do modelo

Exemplo:

```text
Fine Tuning Rocketseat
```

### Nome do Job

Exemplo:

```text
Tuning Rocketseat Job
```

---

### Formato esperado pelo dataset

Ao clicar em **Dataset Format**, a AWS mostra o padrão esperado para cada modelo.

Para o Titan Text Express, o formato é:

```json
{
  "prompt": "...",
  "completion": "..."
}
```

Onde:

* `prompt` → entrada do usuário.
* `completion` → resposta desejada do modelo.

---

### Arquivo JSONL

Cada linha do arquivo contém um objeto JSON.

Exemplo:

```json

{"prompt":"O céu é azul?","completion":"Sim."}
{"prompt":"Qual a capital do Brasil?", "completion":"Brasília."}
```

Formato do arquivo:

```text
training.jsonl
validation.jsonl
```

---

### Adaptação do dataset

Na OpenAI, o dataset possuía outro formato.

Para a AWS, é necessário converter para:

```python
{
    "prompt": example_text,
    "completion": example_label
}
```

A base de dados continua sendo a mesma.

Apenas a estrutura do JSON muda.

---

### Upload dos arquivos no S3

O Bedrock utiliza arquivos armazenados no Amazon S3.

Entrar em:

```text
Amazon S3
```

---

### Criando um bucket

Importante:

O bucket deve estar na mesma região do Bedrock.

Região utilizada:

```text
US East (N. Virginia)
us-east-1
```

Nome de exemplo:

```text
fine-tuning-data-rocketseat
```

Configurações padrão:

* Criptografia habilitada.
* Acesso público bloqueado.

Criar:

```text
Create bucket
```

---

### Upload dos datasets

Enviar:

```text
training.jsonl
validation.jsonl
```

para dentro do bucket.

---

### Obtendo o S3 URI

Após o upload:

Selecionar o arquivo.

Copiar:

```text
Copy S3 URI
```

Exemplo:

```text
s3://fine-tuning-data-rocketseat/training.jsonl
```

e

```text
s3://fine-tuning-data-rocketseat/validation.jsonl
```

Esses caminhos serão utilizados pelo Bedrock.

---

### Configurando o Fine-Tuning

#### Input Data

Arquivo de treinamento:

```text
s3://bucket/training.jsonl
```

---

### Validation Data

Arquivo de validação:

```text
s3://bucket/validation.jsonl
```

---

### Hyperparameters

A AWS já fornece valores padrão.

Nesta aula não foi necessário alterá-los.

---

### Output Data

Define onde serão armazenados:

* Modelo treinado.
* Logs.
* Resultados da validação.

Foi utilizado o mesmo bucket.

Exemplo:

```text
s3://fine-tuning-data-rocketseat/
```

---

### IAM Role

Criar uma role para o treinamento.

Exemplo:

```text
fine-tuning-rocket-role
```

---

### Iniciando o treinamento

Selecionar:

```text
Amazon Titan Text G1 Express
```

e clicar em:

```text
Create Fine-Tuning Job
```

---

### Acompanhando o processo

Menu:

```text
Custom Models
└── Jobs
```

Lá é possível verificar:

* Status do treinamento.
* Jobs em execução.
* Jobs concluídos.

---

### Resultado

Após o término do treinamento:

* O modelo customizado fica disponível no Bedrock.
* Pode ser utilizado normalmente em aplicações e testes.

---

### Resumo da arquitetura

```text
Dataset
(training.jsonl + validation.jsonl)
                │
                ▼
            Amazon S3
                │
                ▼
      Amazon Bedrock Custom Models
                │
                ▼
         Fine-Tuning Job
                │
                ▼
      Modelo customizado treinado
```

---

### Pontos importantes

* O Fine-Tuning reutiliza um modelo já existente.
* O Titan Text G1 Express foi o modelo utilizado.
* O dataset deve estar em formato JSONL.
* Cada linha contém um objeto JSON.
* O formato esperado é:

```json
{
  "prompt": "...",
  "completion": "..."
}
```

* Os arquivos precisam estar no Amazon S3.
* O bucket deve estar na mesma região do Bedrock.
* Os hiperparâmetros padrão foram mantidos.
* Após o treinamento, o modelo aparece em `Custom Models > Jobs`.



# Aula 03 - Provisionando e utilizando o modelo Fine-Tuned

## Objetivo

Após concluir o Fine-Tuning, disponibilizar o modelo para uso através de um **Provisioned Throughput**, realizar testes e remover os recursos para evitar custos desnecessários.

---

# Visão geral

Treinar o modelo não é suficiente.

Depois do treinamento, é necessário provisionar capacidade computacional para que o modelo possa ser utilizado.

Fluxo:

```text
Custom Model
        ↓
Provisioned Throughput
        ↓
Playground
        ↓
Inferência
```

---

# Criando um Provisioned Throughput

Ir em:

```text
Bedrock
└── Models
```

Criar um novo throughput.

Exemplo:

```text
throughput-rocketseat
```

---

# Selecionando o modelo

Escolher:

```text
Fine-Tuning Model
```

e selecionar o modelo criado anteriormente:

```text
FineTuning Rocketseat
```

---

# Commitment Term

Utilizar:

```text
No Commitment
```

Sem compromisso de longo prazo.

---

# Custos

O Provisioned Throughput possui cobrança por hora.

Exemplo mostrado na aula:

| Compromisso   | Custo aproximado |
| ------------- | ---------------- |
| No Commitment | ~20 USD/hora     |
| 1 mês         | ~18 USD/hora     |
| 6 meses       | ~14 USD/hora     |

> O valor é proporcional ao tempo em que o throughput permanecer ativo.

---

# Atenção aos custos

O Fine-Tuning no Bedrock pode se tornar caro.

Recomendação:

* Utilizar créditos da AWS quando possível.
* Testar rapidamente.
* Remover os recursos após os testes.

---

# Status do Throughput

Após a criação:

```text
Bedrock
└── Throughput
```

Inicialmente o status será:

```text
Creating
```

Quando finalizar:

```text
Available
```

o modelo estará pronto para uso.

---

# Utilizando o modelo no Playground

Ir em:

```text
Playground
└── Text
```

Selecionar:

```text
Select GenAI Resource
```

Escolher:

```text
FineTuning Rocketseat
```

---

# Testando o modelo

Foi utilizado o mesmo exemplo empregado no Fine-Tuning do GPT.

Resultado obtido:

```text
No Hate Speech
```

O modelo classificou corretamente o texto como não contendo discurso de ódio.

---

# Modelo utilizado

O Fine-Tuning foi realizado sobre:

```text
Amazon Titan Text G1 Express
```

---

# Comparação com Fine-Tuning do GPT

## Semelhanças

* Processo de Fine-Tuning bastante parecido.
* Dataset supervisionado.
* Arquivos de treinamento e validação.
* Teste posterior do modelo.

## Diferenças

### OpenAI

* Upload direto dos arquivos.
* Processo mais simples.

### AWS Bedrock

* Necessidade de utilizar S3.
* Criação de IAM Role.
* Provisioned Throughput para disponibilizar o modelo.
* Maior controle sobre a infraestrutura.

---

# Cenários empresariais

O Bedrock pode ser interessante para ambientes corporativos porque:

* Muitas empresas já utilizam AWS como provedor de cloud.
* Centraliza segurança e governança.
* Facilita integração com outros serviços da AWS.
* Mantém tudo dentro do ambiente corporativo.

---

# Limpeza do ambiente

Após os testes, remover os recursos para evitar cobranças.

## 1. Excluir o Throughput

```text
Provisioned Throughput
└── Delete
```

---

## 2. Excluir o modelo customizado

```text
Custom Models
└── Delete Model
```

---

# Fluxo completo do Fine-Tuning no Bedrock

```text
Dataset
(training.jsonl + validation.jsonl)
        ↓
Amazon S3
        ↓
Custom Models
        ↓
Fine-Tuning Job
        ↓
Modelo treinado
        ↓
Provisioned Throughput
        ↓
Playground
        ↓
Inferência
        ↓
Limpeza dos recursos
```

---

# Pontos importantes

* Treinar o modelo não o disponibiliza automaticamente.
* É necessário criar um Provisioned Throughput.
* O custo do serviço é elevado.
* A cobrança é feita por hora.
* O modelo utilizado foi o Amazon Titan Text G1 Express.
* Após os testes, é importante excluir:

  * Provisioned Throughput.
  * Modelo customizado.
* A arquitetura do Bedrock é mais voltada para ambientes corporativos e enterprise.
