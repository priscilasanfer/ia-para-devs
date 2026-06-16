# Módulo 3 — RAG Avançado: Parent Document Retriever

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- Por que o RAG simples (Naive/Base RAG) tem limitações estruturais
- O que é o **trade-off entre precisão e contexto** no RAG
- Como o **Parent Document Retriever** resolve esse problema
- Como usar dois storages diferentes para chunks pequenos e grandes
- Como construir chains usando **LCEL** (LangChain Expression Language)
- Como usar `RunnableParallel`, `RunnablePassThrough` e `StringOutputParser`

---

## O problema do Naive RAG

O RAG simples (também chamado de **Naive RAG** ou **Base RAG**) funciona bem para casos simples, mas expõe uma tensão fundamental:

### O trade-off: Precisão vs Contexto

```
Chunks PEQUENOS → Alta precisão na busca    → Pouco contexto para o LLM
Chunks GRANDES  → Baixa precisão na busca   → Muito contexto para o LLM
```

| Situação | Problema |
|---|---|
| Chunk muito pequeno (ex: 200 tokens) | O retriever acha exatamente o trecho certo, mas o LLM recebe pouca informação para elaborar uma resposta completa |
| Chunk muito grande (ex: 4000 tokens) | O LLM tem contexto rico, mas o retriever tem dificuldade de identificar qual chunk é relevante (textos grandes ficam "parecidos" entre si no espaço vetorial) |

**Nenhum tamanho de chunk resolve os dois problemas ao mesmo tempo** — essa é a limitação central do Naive RAG.

---

## A solução: Parent Document Retriever

O **Parent Document Retriever** resolve o trade-off separando as responsabilidades:

- **Child Chunks (pequenos)** → usados para a **busca por similaridade** no VectorDB
- **Parent Chunks (grandes)** → enviados ao **LLM como contexto** para gerar a resposta

```
                 INDEXAÇÃO
────────────────────────────────────────────────────
Documento original
        │
        ├─► Parent Splitter ──► Chunks grandes (4000 tokens) ──► InMemoryStore
        │
        └─► Child Splitter  ──► Chunks pequenos (200 tokens) ──► Embedding ──► ChromaDB


                 CONSULTA
────────────────────────────────────────────────────
Pergunta do usuário
        │
        ▼
  [Embedding da pergunta]
        │
        ▼
  ChromaDB (child chunks)  ← busca semântica precisa
        │
        └─► encontra child chunk relevante
                │
                └─► recupera o Parent Chunk correspondente (via InMemoryStore)
                        │
                        ▼
              [pergunta + Parent Chunk] ──► LLM ──► Resposta
```

**A chave da arquitetura:** cada child chunk mantém uma referência ao seu parent chunk. Quando o retriever encontra um child relevante, ele automaticamente busca e retorna o parent correspondente — garantindo precisão na busca E contexto rico na resposta.

---

## Dois storages: por que são diferentes?

| Storage | Tipo | O que armazena | Por que este tipo |
|---|---|---|---|
| **ChromaDB** | VectorDB (disco) | Child chunks + seus vetores | Precisa suportar busca por similaridade vetorial |
| **InMemoryStore** | Dicionário em memória | Parent chunks (texto puro) | Só precisa recuperar por ID — não precisa de busca vetorial, é simples e rápido |

O `InMemoryStore` é um armazenamento chave-valor simples. Quando o retriever acha um child chunk, ele usa o ID do parent armazenado como metadado para buscar o documento maior na memória.

> **Atenção:** o `InMemoryStore` não persiste em disco. Em produção, você substituiria por um `RedisStore` ou outro storage persistente.

---

## Bibliotecas utilizadas

### Instalação

```bash
pip install notebook langchain langchain-community langchain-openai chromadb
```

### Imports

```python
from langchain.text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain.retrievers import ParentDocumentRetriever
from langchain.storage import InMemoryStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import os
```

**Novidades em relação aos módulos anteriores:**

| Import | Função |
|---|---|
| `ParentDocumentRetriever` | Retriever que gerencia automaticamente a relação parent/child entre chunks |
| `InMemoryStore` | Storage em memória para guardar os documentos pai |
| `RunnableParallel` | Executa múltiplos runnables em paralelo e combina os resultados |
| `RunnablePassthrough` | Passa o input adiante sem modificação (usado para repassar a pergunta) |
| `StrOutputParser` | Converte a resposta do LLM (objeto `AIMessage`) em string simples |

---

## Passo a passo da solução

### 1. Configurar modelos

```python
os.environ["OPENAI_API_KEY"] = "sua-chave-aqui"

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    max_tokens=500
)
```

**`text-embedding-3-large` — por que especificar o modelo de embedding?**

Nos módulos anteriores, `OpenAIEmbeddings()` era instanciado sem parâmetros, usando o modelo padrão (`text-embedding-ada-002`). Aqui foi explicitado o modelo `text-embedding-3-large`, que é mais recente e produz vetores de maior qualidade semântica.

Modelos de embedding disponíveis na OpenAI:
| Modelo | Dimensões | Qualidade | Custo |
|---|---|---|---|
| `text-embedding-ada-002` | 1536 | Boa | Baixo |
| `text-embedding-3-small` | 1536 | Melhor | Baixo |
| `text-embedding-3-large` | 3072 | Melhor ainda | Médio |

---

### 2. Carregar o PDF

```python
pdf_path = "projeto_lei_ia.pdf"

loader = PyPDFLoader(pdf_path, extract_images=False)
pages = loader.load_and_split()

print(len(pages))  # 31 páginas
```

---

### 3. Criar os dois splitters

```python
child_splitter = RecursiveCharacterTextSplitter(chunk_size=200)

parent_splitter = RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=200,
    length_function=len,
    add_start_index=True
)
```

**Por que `chunk_size=200` no child splitter?**

Chunks pequenos aumentam a precisão da busca semântica. Com 200 tokens, cada chunk contém um parágrafo ou ideia muito específica, facilitando o matching com perguntas específicas do usuário.

**Por que o child splitter não tem `chunk_overlap`?**

O overlap é importante quando o chunk vai ser enviado diretamente ao LLM, para que o contexto não seja perdido entre pedaços. Como o child chunk só é usado para busca — e o parent (com overlap) é que vai para o LLM — o overlap no child é menos crítico.

---

### 4. Criar os dois storages

```python
store = InMemoryStore()

vector_db = Chroma(
    embedding_function=embeddings,
    persist_directory="parent_child_vector_db"
)
```

---

### 5. Criar o Parent Document Retriever

```python
retriever = ParentDocumentRetriever(
    vectorstore=vector_db,
    docstore=store,
    child_splitter=child_splitter,
    parent_splitter=parent_splitter
)

retriever.add_documents(pages, ids=None)
```

**Parâmetros do `ParentDocumentRetriever`:**

| Parâmetro | O que recebe | Função |
|---|---|---|
| `vectorstore` | ChromaDB | Onde os child chunks (vetorizados) são armazenados e buscados |
| `docstore` | InMemoryStore | Onde os parent chunks (texto puro) são armazenados |
| `child_splitter` | Splitter de 200 tokens | Define como dividir em chunks pequenos para busca |
| `parent_splitter` | Splitter de 4000 tokens | Define como dividir em chunks grandes para contexto |

**O que `.add_documents(pages, ids=None)` faz internamente:**
1. Aplica o `parent_splitter` nas páginas → gera parent chunks → salva no `InMemoryStore`
2. Para cada parent chunk, aplica o `child_splitter` → gera child chunks
3. Em cada child chunk, adiciona um metadado apontando para o ID do parent correspondente
4. Vetoriza os child chunks com o embedding model → salva no ChromaDB

---

### 6. Construir o prompt

```python
template = """Você é um especialista em legislação e tecnologia.
Responda a pergunta abaixo utilizando o contexto informado.

Query: {question}

Contexto: {context}"""

rag_prompt = ChatPromptTemplate.from_template(template)
```

**Diferença do módulo anterior:**

Aqui foi usado `ChatPromptTemplate.from_template()` com uma string simples (sem separação explícita de roles `system`/`user`). Isso ainda funciona bem — o LangChain automaticamente envolve o template numa mensagem de usuário.

---

### 7. Construir a chain com LCEL

```python
output_parser = StrOutputParser()

setup_and_retrieval = RunnableParallel(
    question=RunnablePassthrough(),
    context=retriever
)

chain = setup_and_retrieval | rag_prompt | llm | output_parser
```

**O que é LCEL (LangChain Expression Language)?**

LCEL é uma forma declarativa de compor pipelines no LangChain usando o operador `|` (pipe). Cada componente recebe o output do anterior como input:

```
input
  │
  ▼
setup_and_retrieval   ← RunnableParallel: executa question e context em paralelo
  │
  ▼
rag_prompt            ← injeta question e context no template
  │
  ▼
llm                   ← envia o prompt formatado ao modelo
  │
  ▼
output_parser         ← converte AIMessage em string
  │
  ▼
resposta final (string)
```

**`RunnableParallel` — por que é necessário?**

O prompt precisa de dois inputs: `question` (a pergunta) e `context` (os documentos relevantes). O `RunnableParallel` executa ambos em paralelo a partir da mesma entrada:

- `question=RunnablePassthrough()` → passa a pergunta do usuário sem modificação
- `context=retriever` → executa o retriever com a pergunta e retorna os parent chunks

```python
# Fluxo do RunnableParallel:
# Input: "Quais os riscos do marco legal de IA?"
# ┌─ question ─► RunnablePassthrough ─► "Quais os riscos do marco legal de IA?"
# └─ context  ─► retriever           ─► [parent_chunk_1, parent_chunk_2, ...]
# Output: {"question": "...", "context": [...]}
```

**`RunnablePassthrough` — o que faz?**

É um componente identidade — recebe o input e o repassa sem modificação. É necessário aqui porque o `RunnableParallel` precisa de um runnable para cada chave, e queremos apenas repassar a pergunta.

**`StrOutputParser` — por que é necessário?**

O LLM retorna um objeto `AIMessage` (não uma string simples). O `StrOutputParser` extrai apenas o texto da resposta, tornando o output da chain uma string diretamente utilizável.

---

### 8. Executar a consulta

```python
response = chain.invoke("Quais os principais riscos do marco legal de IA?")
print(response)
```

---

## Comparativo: Naive RAG vs Parent Document Retriever

| Aspecto | Naive RAG | Parent Document Retriever |
|---|---|---|
| **Chunks para busca** | Chunks de tamanho único (ex: 4000 tokens) | Child chunks pequenos (ex: 200 tokens) |
| **Chunks para contexto** | Os mesmos chunks da busca | Parent chunks maiores (ex: 4000 tokens) |
| **Precisão na busca** | Limitada (chunks grandes = vetores genéricos) | Alta (chunks pequenos = vetores específicos) |
| **Contexto para o LLM** | Dependente do chunk size único | Rico (parent chunks maiores) |
| **Storages necessários** | 1 (VectorDB) | 2 (VectorDB + InMemoryStore) |
| **Complexidade de código** | Baixa | Média |
| **Complexidade conceitual** | Baixa | Média-Alta |
| **Resolve o trade-off?** | Não | Parcialmente |

---

## Código completo

```python
import os
from langchain.text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain.retrievers import ParentDocumentRetriever
from langchain.storage import InMemoryStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Configuração
os.environ["OPENAI_API_KEY"] = "sua-chave-aqui"

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
llm = ChatOpenAI(model_name="gpt-3.5-turbo", max_tokens=500)

# Carregar PDF
loader = PyPDFLoader("documento.pdf", extract_images=False)
pages = loader.load_and_split()

# Splitters
child_splitter = RecursiveCharacterTextSplitter(chunk_size=200)
parent_splitter = RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=200,
    length_function=len,
    add_start_index=True
)

# Storages
store = InMemoryStore()
vector_db = Chroma(
    embedding_function=embeddings,
    persist_directory="parent_child_vector_db"
)

# Retriever
retriever = ParentDocumentRetriever(
    vectorstore=vector_db,
    docstore=store,
    child_splitter=child_splitter,
    parent_splitter=parent_splitter
)
retriever.add_documents(pages, ids=None)

# Prompt
template = """Você é um especialista em legislação e tecnologia.
Responda a pergunta abaixo utilizando o contexto informado.

Query: {question}

Contexto: {context}"""
rag_prompt = ChatPromptTemplate.from_template(template)

# Chain (LCEL)
output_parser = StrOutputParser()
setup_and_retrieval = RunnableParallel(
    question=RunnablePassthrough(),
    context=retriever
)
chain = setup_and_retrieval | rag_prompt | llm | output_parser

# Consulta
response = chain.invoke("Quais os principais riscos do marco legal de IA?")
print(response)
```

---

## Quando usar Parent Document Retriever?

**Use quando:**
- Seus documentos têm parágrafos ou seções pequenas e específicas (boa para precisão na busca)
- Mas as respostas precisam de contexto de parágrafos vizinhos para fazerem sentido
- Você está tendo respostas incompletas ou sem contexto suficiente com Naive RAG

**Ainda pode ter limitações com:**
- O problema do conhecimento de mundo (permanece)
- A perda de informação no retriever (reduzida, mas não eliminada)
- Documentos com estrutura muito irregular

---

## Próximos passos no módulo

- Outras arquiteturas avançadas de RAG que o mercado está adotando
- Abordagens para resolver os problemas remanescentes (conhecimento de mundo, perda de informação)
