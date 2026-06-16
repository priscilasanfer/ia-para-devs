# Módulo 3 — RAG Avançado: Contextual Compression (Rerank)

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- O que é o **Contextual Compression RAG** (também chamado de Reranker)
- A diferença fundamental entre **BiEncoder** e **CrossEncoder**
- Por que o CrossEncoder não pode ser usado diretamente desde o início
- Como funciona o **processo de dois estágios**: retrieval + reranking
- Como usar a API da **Cohere** para reranking
- Como montar o `ContextualCompressionRetriever` com LangChain

---

## O problema que o Reranker resolve

O Naive RAG usa apenas um critério para selecionar documentos: **similaridade vetorial** (distância entre o vetor da query e os vetores dos chunks). Esse método funciona, mas tem um problema: ao vetorizar query e documento **separadamente** e depois comparar as distâncias, perde-se parte da informação semântica que só aparece quando os dois textos são analisados **juntos**.

---

## BiEncoder vs CrossEncoder

### BiEncoder — o que o Naive RAG usa

```
Documento ──► Embedding Model ──► Vetor do documento
                                         │
                                    Comparação de
                                    similaridade (distância)
                                         │
Query      ──► Embedding Model ──► Vetor da query
```

- Cada texto é vetorizado **separadamente**
- A similaridade é calculada **depois**, comparando os vetores
- **Rápido** — o embedding dos documentos é feito uma vez (assíncrono, em batch)
- **Menos preciso** — a interação semântica entre query e documento não é capturada diretamente

### CrossEncoder — o que o Reranker usa

```
[Query + Documento juntos] ──► Modelo de classificação ──► Score de relevância
```

- Query e documento são passados **juntos** ao modelo
- O modelo calcula um **score de relevância direto** entre os dois textos
- **Mais preciso** — captura a interação semântica entre query e documento
- **Mais lento** — precisa processar cada par (query, documento) individualmente

---

## Por que não usar CrossEncoder desde o início?

Se o CrossEncoder é mais preciso, por que não substituir o BiEncoder completamente?

**O problema é o volume de processamento em tempo real:**

Imagine uma base com 10.000 chunks. Para cada pergunta de um usuário:
- O BiEncoder calcula apenas 1 vetor (o da query) e compara com os 10.000 vetores já salvos → **rápido**
- O CrossEncoder precisaria processar 10.000 pares (query + cada chunk) ao mesmo tempo → **inviável em produção**

**A solução: usar os dois em sequência (two-stage retrieval)**

```
Fase 1 — BiEncoder (rápido, candidatos)
  ↓ recupera os Top-K mais similares (ex: 10 documentos)

Fase 2 — CrossEncoder (preciso, reranking)
  ↓ processa os 10 pares (query + documento)
  ↓ gera um novo ranking de relevância
  ↓ retorna os Top-N melhores (ex: 3 documentos)

  ↓ LLM gera a resposta com os 3 melhores documentos
```

O CrossEncoder só precisa processar os 10 candidatos pré-selecionados, não os 10.000 originais. Isso torna o processo viável em tempo real.

---

## Arquitetura Contextual Compression RAG

```
        INDEXAÇÃO (feita uma vez, assíncrona)
────────────────────────────────────────────────
PDF ──► Chunks ──► BiEncoder ──► ChromaDB


        CONSULTA (em tempo real)
────────────────────────────────────────────────
Pergunta do usuário
    │
    ▼
[BiEncoder da query]
    │
    ▼
ChromaDB ──► Top-10 chunks mais similares   ← NaiveRetriever (k=10)
    │
    ▼
[CrossEncoder: query + cada chunk juntos]   ← CohereRerank
    │
    ▼
Top-3 chunks reranqueados                   ← top_n=3
    │
    ▼
[pergunta + 3 chunks] ──► LLM ──► Resposta
```

---

## O que é a Cohere?

**Cohere** é uma plataforma de IA que oferece modelos de linguagem via API, similar à OpenAI. Ela fornece um modelo de Rerank especializado (`rerank-english-v2.0` e outros) que implementa o CrossEncoder de forma otimizada.

- Cadastro em: [cohere.com](https://cohere.com)
- Oferece tier gratuito para uso em desenvolvimento e testes
- O LangChain tem integração nativa via `langchain-cohere`

---

## Bibliotecas utilizadas

### Instalação

```bash
pip install notebook langchain langchain-community langchain-openai chromadb langchain-cohere
```

### Imports

```python
from langchain.text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain.retrievers import ContextualCompressionRetriever
from langchain_cohere import CohereRerank
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import os
```

**Novidade em relação aos módulos anteriores:**

| Import | Função |
|---|---|
| `ContextualCompressionRetriever` | Retriever que encadeia um retriever base com um compressor (o reranker) |
| `CohereRerank` | Implementação do CrossEncoder usando a API da Cohere |

---

## Passo a passo da solução

### 1. Configurar modelos

```python
os.environ["OPENAI_API_KEY"] = "sua-chave-openai"
os.environ["COHERE_API_KEY"] = "sua-chave-cohere"

embeddings_model = OpenAIEmbeddings(model="text-embedding-3-small")

llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    max_tokens=300
)
```

---

### 2. Carregar e dividir o PDF

```python
loader = PyPDFLoader("documento.pdf", extract_images=False)
pages = loader.load_and_split()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=20,
    length_function=len,
    add_start_index=True
)

chunks = text_splitter.split_documents(pages)
```

**Por que chunk_size=4000 aqui (igual ao Naive RAG)?**

Diferente do Parent Document Retriever, o Contextual Compression não precisa de chunks pequenos para melhorar a precisão — isso é responsabilidade do CrossEncoder. O chunk maior garante que cada unidade de documento enviada ao CrossEncoder tenha contexto suficiente para uma avaliação de relevância precisa.

---

### 3. Criar o VectorDB e o NaiveRetriever

```python
vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings_model,
    persist_directory="naive_db"
)

naive_retriever = vector_db.as_retriever(search_kwargs={"k": 10})
```

**Por que `k=10` e não `k=3` como antes?**

O NaiveRetriever serve como **filtro inicial** — ele não precisa ser preciso, só precisa trazer candidatos suficientes para o CrossEncoder trabalhar. Com `k=10`, o Cohere Rerank tem uma amostra razoável para reranquear e identificar os 3 realmente mais relevantes.

Se usássemos `k=3` diretamente, o reranker teria poucos documentos para trabalhar — e se os 3 documentos do BiEncoder não incluíssem o melhor, o reranker não conseguiria corrigi-lo.

```
k muito pequeno (ex: 3): pouca margem para o reranker corrigir
k muito grande (ex: 50): mais processamento no CrossEncoder, custo maior
k=10: bom equilíbrio entre cobertura e custo
```

---

### 4. Criar o Reranker (CrossEncoder)

```python
reranker = CohereRerank(top_n=3)
```

**`top_n=3` — o que faz?**

Após receber os 10 documentos do NaiveRetriever, o `CohereRerank` processa cada par (query + documento) com o CrossEncoder e retorna os **3 documentos com maior score de relevância**, em nova ordem.

O score do CrossEncoder considera a relevância semântica do documento **em relação à pergunta específica**, não apenas a proximidade vetorial geral — por isso o ranking pode mudar significativamente em relação ao BiEncoder.

---

### 5. Criar o ContextualCompressionRetriever

```python
compression_retriever = ContextualCompressionRetriever(
    base_compressor=reranker,
    base_retriever=naive_retriever
)
```

**Parâmetros:**

| Parâmetro | O que recebe | Função |
|---|---|---|
| `base_retriever` | NaiveRetriever (k=10) | Executa a busca inicial por similaridade vetorial (BiEncoder) |
| `base_compressor` | CohereRerank (top_n=3) | Recebe os documentos do retriever base e os reranqueia (CrossEncoder) |

O `ContextualCompressionRetriever` orquestra os dois estágios automaticamente: quando chamado com uma query, ele primeiro executa o `base_retriever` e então passa o resultado para o `base_compressor`.

---

### 6. Construir o prompt e a chain

```python
template = """Você é um especialista em legislação e tecnologia.
Responda a pergunta abaixo utilizando o contexto informado.

Query: {question}

Contexto: {context}"""

rag_prompt = ChatPromptTemplate.from_template(template)
output_parser = StrOutputParser()

setup_retrieval = RunnableParallel(
    question=RunnablePassthrough(),
    context=compression_retriever
)

chain = setup_retrieval | rag_prompt | llm | output_parser
```

A estrutura da chain é idêntica ao módulo anterior (Parent RAG). A única diferença é que o `context` agora usa o `compression_retriever` (que internamente executa NaiveRetriever → Cohere Rerank) em vez do `ParentDocumentRetriever`.

---

### 7. Executar a consulta

```python
response = chain.invoke("Quais são os principais pontos de risco do marco legal de IA?")
print(response)
```

---

## Comparativo entre as três arquiteturas de RAG

| Aspecto | Naive RAG | Parent Document Retriever | Contextual Compression (Rerank) |
|---|---|---|---|
| **Método de busca** | BiEncoder | BiEncoder (child chunks) | BiEncoder + CrossEncoder |
| **Precisão da busca** | Média | Alta (chunks pequenos) | Alta (reranking semântico) |
| **Contexto para o LLM** | Médio (chunk único) | Rico (parent chunk) | Médio (chunks reranqueados) |
| **Número de retrievers** | 1 | 1 (ParentDocumentRetriever) | 2 (naive → compressor) |
| **Modelos externos** | Apenas OpenAI | Apenas OpenAI | OpenAI + Cohere |
| **Custo** | Baixo | Médio | Médio-alto |
| **Storages** | VectorDB | VectorDB + InMemoryStore | VectorDB |
| **Complexidade de código** | Baixa | Média | Média |
| **Problema resolvido** | — | Precision vs Context | Qualidade do ranking |

---

## Código completo

```python
import os
from langchain.text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain.retrievers import ContextualCompressionRetriever
from langchain_cohere import CohereRerank
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Configuração
os.environ["OPENAI_API_KEY"] = "sua-chave-openai"
os.environ["COHERE_API_KEY"] = "sua-chave-cohere"

embeddings_model = OpenAIEmbeddings(model="text-embedding-3-small")
llm = ChatOpenAI(model_name="gpt-3.5-turbo", max_tokens=300)

# Carregar e dividir PDF
loader = PyPDFLoader("documento.pdf", extract_images=False)
pages = loader.load_and_split()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=20,
    length_function=len,
    add_start_index=True
)
chunks = text_splitter.split_documents(pages)

# VectorDB + NaiveRetriever (Fase 1: BiEncoder)
vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings_model,
    persist_directory="naive_db"
)
naive_retriever = vector_db.as_retriever(search_kwargs={"k": 10})

# Reranker (Fase 2: CrossEncoder via Cohere)
reranker = CohereRerank(top_n=3)

# Retriever final com dois estágios
compression_retriever = ContextualCompressionRetriever(
    base_compressor=reranker,
    base_retriever=naive_retriever
)

# Prompt
template = """Você é um especialista em legislação e tecnologia.
Responda a pergunta abaixo utilizando o contexto informado.

Query: {question}

Contexto: {context}"""
rag_prompt = ChatPromptTemplate.from_template(template)

# Chain (LCEL)
output_parser = StrOutputParser()
setup_retrieval = RunnableParallel(
    question=RunnablePassthrough(),
    context=compression_retriever
)
chain = setup_retrieval | rag_prompt | llm | output_parser

# Consulta
response = chain.invoke("Quais são os principais pontos de risco do marco legal de IA?")
print(response)
```

---

## Quando usar Contextual Compression (Rerank)?

**Use quando:**
- A qualidade das respostas do Naive RAG está baixa por documentos irrelevantes contaminando o contexto
- Você precisa de maior precisão semântica na seleção de documentos
- Seu domínio tem muitos documentos com vocabulário similar mas relevância diferente

**Considere o trade-off:**
- Adiciona latência (chamada à API da Cohere + processamento do CrossEncoder)
- Adiciona custo (API da Cohere, além da OpenAI)
- Requer gerenciamento de mais uma chave de API

---

## Próximos passos no módulo

- **Deploy do RAG como API**: colocar uma das soluções RAG construídas na cloud e expô-la como serviço REST para integração com aplicações mobile e web
