# Módulo 3 — Otimizando LLMs com RAG: Documentos PDF

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- O que são LLMs e quais são suas limitações
- Por que o RAG existe e qual problema ele resolve
- Componentes da arquitetura RAG (Embedding Model, VectorDB, LLM)
- Como dividir documentos em chunks
- Como vetorizar e armazenar documentos
- Como buscar documentos relevantes e gerar respostas com LLM
- Ferramentas prontas de RAG no mercado
- Construção de uma solução RAG com LangChain + ChromaDB + OpenAI

---

## Conceitos fundamentais

### O que são LLMs?

**LLMs (Large Language Models)** são modelos de linguagem treinados com enormes volumes de dados para aprender padrões linguísticos. Eles conseguem realizar tarefas como:

- Tradução de texto
- Classificação
- Geração de texto
- Resumo e interpretação de documentos

Exemplos populares:
| Modelo | Empresa |
|---|---|
| GPT (ChatGPT) | OpenAI |
| LLaMA | Meta |
| Gemini | Google |
| Granite | IBM |

---

### Limitações dos LLMs

Mesmo sendo poderosos, os LLMs têm limitações importantes:

| Limitação | Detalhes |
|---|---|
| **Data de corte** | Os modelos são treinados até uma data específica. O GPT-3.5, por exemplo, foi treinado com dados até 2021. Eventos recentes não são conhecidos pelo modelo. |
| **Dados públicos** | Os modelos são treinados com dados públicos — e há controvérsia sobre quais dados foram usados (ex: processo do New York Times contra a OpenAI). |
| **Sem dados privados** | O modelo não tem acesso às informações da sua empresa, seus documentos internos, suas regras de negócio. |
| **Limite de prompt** | Existe um limite de caracteres (tokens) que você pode enviar em uma única mensagem para o LLM. |

---

### A solução inicial: contexto no prompt

Uma forma simples de contornar as limitações é **enviar o documento junto com a pergunta**. Por exemplo:

```
[texto da matéria do Senado]

Me explique o que o Senado aprovou no dia 05/06.
```

Dessa forma, o LLM responde baseado no conteúdo enviado, mesmo que seja mais recente que seu treinamento.

**Problema:** isso não escala. Para documentos grandes (como um PDF de 31 páginas), o conteúdo ultrapassa o limite de tokens do modelo e gera erro.

---

## O que é RAG?

**RAG** = **Retrieval Augmented Generation** (Geração Aumentada por Recuperação)

É uma técnica que combina:
1. **Recuperação** de informações relevantes de uma base de conhecimento
2. **Geração** de respostas pelo LLM usando essas informações como contexto

Em vez de copiar e colar manualmente, o sistema automaticamente encontra os trechos mais relevantes para a pergunta e os envia ao LLM.

---

## Componentes do RAG

### 1. Bases de Informação

As fontes de onde os dados são extraídos:
- Documentos PDF
- Bancos de dados
- Sites
- APIs

### 2. Embedding Model

O **Embedding Model** é um modelo que transforma texto (ou outros objetos) em **vetores numéricos**.

**Por que transformar em números?**

Computadores processam números com muito mais eficiência do que texto. Modelos de IA, no fundo, trabalham com representações numéricas — não com palavras no sentido humano.

**Por que vetores são úteis?**

Com vetores, é possível calcular a **similaridade entre textos** usando conceitos de álgebra linear (como distância euclidiana). Textos com significado similar ficam "próximos" no espaço vetorial.

```
"férias do funcionário"  →  [0.82, 0.14, 0.56, ...]
"solicitação de folga"   →  [0.79, 0.18, 0.51, ...]  ← similar!
"política de preços"     →  [0.12, 0.91, 0.03, ...]  ← diferente
```

### 3. Vector Database (VectorDB)

É um banco de dados especializado em **armazenar e consultar vetores**.

Diferente de um banco relacional que busca por igualdade exata, o VectorDB busca por **similaridade** — ou seja, encontra os vetores mais próximos a um vetor de consulta.

**Opções disponíveis:**

| Banco | Tipo | Observação |
|---|---|---|
| **Chroma** | Open source | Usado no curso |
| **Pinecone** | Pago | Alta performance, muito utilizado |
| **Redis** | Open source / Pago | Suporte vetorial adicionado |
| **Elasticsearch** | Open source / Pago | Suporte vetorial adicionado |

### 4. LLM

O modelo de linguagem que gera a resposta final. No curso, foi usado o **GPT-3.5-turbo** da OpenAI por custo-benefício.

---

## Arquitetura RAG — passo a passo

```
INDEXAÇÃO (feita uma vez, em batch)
─────────────────────────────────────────────────
Documentos/Sites/DB
        ↓
   [Chunking]          ← divide o doc em pedaços menores
        ↓
  [Embedding Model]    ← transforma cada chunk em vetor
        ↓
   [Vector DB]         ← salva os vetores


CONSULTA (em tempo real, por pergunta)
─────────────────────────────────────────────────
  Pergunta do usuário
        ↓
  [Embedding Model]    ← transforma a pergunta em vetor
        ↓
   [Vector DB]         ← busca os chunks mais similares
        ↓
  chunks relevantes + pergunta
        ↓
      [LLM]            ← gera a resposta
        ↓
  Resposta ao usuário
```

---

## Chunking — divisão de documentos

### O que é?

**Chunking** é o processo de dividir um documento grande em pedaços menores (**chunks**) antes de vetorizar.

### Por que é necessário?

- Um documento de 31 páginas não pode ser enviado inteiro ao LLM (limite de tokens)
- Vetorizar um documento inteiro tornaria a busca por similaridade muito imprecisa
- Chunks menores permitem identificar com precisão *qual trecho* responde a pergunta

### Parâmetros importantes

| Parâmetro | O que faz | Valor usado no curso |
|---|---|---|
| `chunk_size` | Tamanho máximo de cada chunk (em tokens) | 4000 tokens |
| `chunk_overlap` | Quantos tokens se repetem entre chunks consecutivos | 20 tokens |

**Por que usar `chunk_overlap`?**

Imagine que uma ideia importante começa no final do chunk 1 e termina no início do chunk 2. Sem overlap, essa ideia ficaria "cortada" e incompleta em ambos os chunks. O overlap garante que haja continuidade de contexto entre pedaços.

```
Chunk 1: [...texto... final do parágrafo A]
                                    ↕ overlap de 20 tokens
Chunk 2:       [final do parágrafo A... texto... próximo assunto]
```

**Dica prática:** ajuste o `chunk_size` de acordo com o tipo de documento:
- Documentos legais ou técnicos longos → 2000–4000 tokens
- FAQs com respostas curtas → 500–1000 tokens
- Não ultrapasse 4000 tokens, pois chunks muito grandes reduzem a precisão da busca

---

## Ferramentas prontas de RAG

Antes de construir do zero, vale conhecer soluções que já implementam RAG:

| Ferramenta | O que faz |
|---|---|
| **AskYourPDF** | Permite fazer perguntas sobre um PDF enviado |
| **ChatBase** | Cria um chatbot baseado em documentos, integrável a sites |
| **OpenAI Assistants** | A própria plataforma da OpenAI oferece RAG com upload de arquivos e VectorStore |
| **Custom GPTs** | GPTs personalizados com documentos de base |

> A OpenAI lançou o recurso de Assistants com file search e VectorStore, o que "matou" startups que vendiam exatamente isso como produto — virou uma feature nativa da plataforma.

---

## Bibliotecas utilizadas

### LangChain

Framework Python que abstrai todo o fluxo do RAG:
- Splitting de documentos
- Criação de embeddings
- Conexão com VectorDBs
- Construção de prompts (chains)
- Integração com LLMs

### LlamaIndex

Alternativa ao LangChain, com foco em indexação e consulta de documentos. Será usado em módulos posteriores do curso.

---

## Construção do RAG — código comentado

### Instalação das dependências

```bash
pip install notebook langchain langchain-openai langchain-community chromadb pypdf
```

### Importações

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain.chains.question_answering import load_qa_chain
import os
```

**Por que cada import:**

| Import | Função |
|---|---|
| `RecursiveCharacterTextSplitter` | Divide o documento em chunks respeitando caracteres naturais de quebra (parágrafos, frases) |
| `OpenAIEmbeddings` | Modelo da OpenAI para transformar texto em vetores |
| `ChatOpenAI` | LLM da OpenAI para geração das respostas |
| `Chroma` | VectorDB open source para armazenar e consultar vetores |
| `PyPDFLoader` | Carrega arquivos PDF como documentos LangChain |
| `load_qa_chain` | Monta a "chain" de perguntas e respostas (prompt + LLM) |

---

### Configuração da API e modelos

```python
os.environ["OPENAI_API_KEY"] = "sua-chave-aqui"

embedding_model = OpenAIEmbeddings()

llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    max_tokens=200
)
```

**Por que `max_tokens=200`?**

A OpenAI cobra por tokens (entrada + saída). O parâmetro `max_tokens` limita o tamanho máximo da resposta gerada, controlando o custo. Para testes e desenvolvimento, 200 tokens é suficiente para verificar se o sistema está funcionando.

> **O que são tokens?** Tokens são unidades de texto — aproximadamente palavras, mas não exatamente. Uma palavra pode ter 1 ou mais tokens, e algumas sequências de palavras são tratadas como um único token. O custo da API é calculado com base no total de tokens de entrada (prompt + documentos) e saída (resposta).

---

### Carregamento do PDF

```python
pdf_path = "meu_documento.pdf"

loader = PyPDFLoader(pdf_path, extract_images=False)
pages = loader.load_and_split()
```

**Parâmetros:**
- `extract_images=False` — ignora imagens no PDF, carregando apenas o texto
- `.load_and_split()` — carrega o PDF e já divide por páginas

---

### Chunking

```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=20,
    length_function=len,
    add_start_index=True
)

chunks = splitter.split_documents(pages)
```

**Por que `RecursiveCharacterTextSplitter`?**

Esse splitter tenta dividir o texto respeitando separadores naturais (parágrafos, frases, palavras) de forma recursiva. Ele é mais inteligente que um simples corte por número de caracteres, preservando melhor o contexto semântico dos trechos.

**Parâmetros:**
- `chunk_size=4000` — tamanho máximo de cada chunk em tokens
- `chunk_overlap=20` — tokens compartilhados entre chunks consecutivos para manter contexto
- `length_function=len` — função usada para medir o tamanho do chunk
- `add_start_index=True` — adiciona metadado com a posição do chunk no documento original

---

### Salvando no VectorDB

```python
db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory="textindex"
)
```

**O que acontece aqui:**
1. Para cada chunk, o `embedding_model` calcula o vetor correspondente
2. O par (texto do chunk, vetor) é salvo no diretório `textindex`
3. O ChromaDB persiste os dados em disco — não é necessário reprocessar o PDF toda vez

> **Nota:** versões mais recentes do ChromaDB persistem automaticamente. O método `.persist()` foi descontinuado.

---

### Carregando o VectorDB (sem reprocessar)

```python
vector_db = Chroma(
    persist_directory="textindex",
    embedding_function=embedding_model
)
```

Na próxima execução, carrega os vetores já salvos em disco, sem precisar reprocessar o PDF.

---

### Criando o Retriever

```python
retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)
```

**O que é o Retriever?**

É o componente responsável por receber uma pergunta vetorizada e buscar no VectorDB os chunks mais relevantes.

**Por que `k=3`?**

O parâmetro `k` define quantos chunks serão retornados. Com `k=3`, o sistema retorna os 3 trechos do documento com maior similaridade à pergunta. Esses 3 chunks são enviados juntos ao LLM como contexto.

---

### Criando a Chain de QA

```python
chain = load_qa_chain(
    llm=llm,
    chain_type="stuff"
)
```

**O que é a Chain?**

É o encadeamento que monta o prompt final e chama o LLM. Ela pega os documentos relevantes + a pergunta e os formata em um prompt estruturado para o modelo.

**Por que `chain_type="stuff"`?**

O tipo `"stuff"` é o mais simples: pega todos os documentos relevantes e os "joga" (stuff) diretamente no prompt. É adequado quando os chunks recuperados cabem no contexto do modelo.

Outros tipos existentes:
- `"map_reduce"` — processa cada documento separadamente e combina os resultados (útil para muitos documentos)
- `"refine"` — processa documentos sequencialmente, refinando a resposta a cada etapa
- `"map_rerank"` — pontua cada resposta individual e retorna a melhor

---

### Função de consulta

```python
def ask(question: str) -> str:
    context = retriever.get_relevant_documents(question)
    
    answer = chain(
        {
            "input_documents": context,
            "question": question
        },
        return_only_outputs=True
    )
    
    return answer["output_text"]

# Uso
user_question = input("Sua pergunta: ")
answer = ask(user_question)
print(answer)
```

**Fluxo da função:**
1. A pergunta é passada para o `retriever`, que a vetoriza e busca os chunks mais relevantes
2. Os chunks encontrados ficam armazenados em `context`
3. A `chain` recebe os documentos relevantes + a pergunta e monta o prompt para o LLM
4. O LLM gera a resposta com base nesse contexto
5. A resposta é retornada

---

## Resumo do fluxo completo

```
1. Carrega o PDF                     PyPDFLoader
2. Divide em páginas                 .load_and_split()
3. Divide em chunks                  RecursiveCharacterTextSplitter
4. Vetoriza e salva                  Chroma.from_documents()
──────────────────── (acima: feito uma vez) ────────────────────
5. Carrega o VectorDB                Chroma(persist_directory=...)
6. Cria o Retriever                  .as_retriever(k=3)
7. Cria a Chain                      load_qa_chain(chain_type="stuff")
──────────────────── (abaixo: por pergunta) ─────────────────────
8. Recebe a pergunta                 input()
9. Busca chunks relevantes           retriever.get_relevant_documents()
10. Monta o prompt                   chain(input_documents, question)
11. LLM gera a resposta              ChatOpenAI
12. Exibe a resposta                 print()
```

---

## Pontos importantes para produção

- **Não versione sua API Key.** Use variáveis de ambiente ou um arquivo `.env` com `python-dotenv`
- **Ajuste o `chunk_size`** de acordo com o tipo e tamanho dos seus documentos
- **Ajuste o `k`** do retriever: mais chunks = mais contexto, mas também mais tokens (e custo)
- **Ajuste o `max_tokens`** do LLM conforme o tamanho de resposta que você precisa
- **Reutilize o VectorDB**: o processamento dos documentos (chunking + embedding) é feito uma vez. Nas consultas seguintes, carregue apenas o banco já persistido

---

## Próximos passos no módulo

- Casos de uso avançados de RAG
- Limitações do RAG simples e como o mercado resolve
- Construção de solução RAG com **LlamaIndex**
- Integração com outras fontes de dados (sites, bancos de dados)
