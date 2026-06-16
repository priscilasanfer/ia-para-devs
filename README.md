# IA para Devs — Rocketseat

Repositório de estudos da formação **[IA para Devs](https://app.rocketseat.com.br/jornada/ia-para-devs/visao-geral)** da Rocketseat.

Cada módulo tem um README detalhado com conceitos, exemplos de código comentados, diagramas de fluxo e comparativos — escrito para servir como material de referência mesmo depois do curso.

---

## Estrutura

```
.
├── 01 Introdução à IA
├── 02 Desenvolvendo Chatbots
├── 03 Otimizando LLMs com RAG
│   ├── 01 RAG documentos PDF       ← README
│   ├── 02 RAG Code Review          ← README
│   ├── 03 RAG Avançado
│   │   ├── 01 Parent RAG           ← README
│   │   └── 02 Compressor RAG       ← README
│   ├── 04 Deploy RAG               ← README
│   └── 05 Desafio
├── 04 Otimizando LLMs com Fine Tuning
│   ├── README.md                   ← visão geral do módulo
│   ├── 01 Dataset                  ← README
│   ├── 02 OpenAI                   ← README
│   ├── 03 AWS Bedrock              ← README
│   ├── 04 Alternativas (BERT)      ← README
│   └── 05 Desafio
├── 05 Agentes de IA
│   ├── 01 Introdução               ← README
│   ├── 02 CrewAI                   ← README
│   ├── 03 AutoGen Studio           ← README
│   └── 04 Desafio
├── 06 Prompt Engineering           ← README
└── requirements.txt
```

---

## Módulos

### 01 — Introdução à IA

Fundamentos de Inteligência Artificial: o que são LLMs, como funcionam, diferenças entre modelos, e o panorama atual do mercado de IA.

---

### 02 — Desenvolvendo Chatbots

Construção de chatbots com ferramentas como Watson Assistant e Dialogflow. Fluxos de conversa, intenções, entidades e integração com APIs.

---

### 03 — Otimizando LLMs com RAG

**RAG (Retrieval Augmented Generation):** técnica que conecta LLMs a bases de conhecimento externas, superando a limitação do treinamento estático.

| Submódulo | Conteúdo | Notebook |
|---|---|---|
| [RAG com PDFs](03%20Otimizando%20LLMs%20com%20RAG/01%20RAG%20documentos%20PDF/README.md) | Pipeline completo: carregamento de PDF → chunks → embeddings → ChromaDB → consulta | `rag.ipynb` |
| [RAG Code Review](03%20Otimizando%20LLMs%20com%20RAG/02%20RAG%20Code%20Review/README.md) | Assistente de revisão de código com base de contexto local | `code-review-rag.ipynb` |
| [Parent RAG](03%20Otimizando%20LLMs%20com%20RAG/03%20RAG%20Avançado/01%20Parent%20RAG/README.md) | Chunks filhos para busca + chunks pais para contexto completo | `parentRag.ipynb` |
| [Compressor RAG (Rerank)](03%20Otimizando%20LLMs%20com%20RAG/03%20RAG%20Avançado/02%20Compressor%20RAG%20(Rerank)/README.md) | Reranking dos chunks recuperados antes de enviar ao LLM | `rerankRAG.ipynb` |
| [Deploy RAG](03%20Otimizando%20LLMs%20com%20RAG/04%20Deploy%20RAG/readme.md) | Empacotamento com Docker e deploy do pipeline RAG | `simple_rag.py` + `Dockerfile` |

**Stack:** Python · LangChain · ChromaDB · OpenAI · Docker

---

### 04 — Otimizando LLMs com Fine Tuning

**Fine Tuning:** especialização de um LLM em um domínio específico usando dados próprios, gerando um modelo customizado mais preciso e barato de operar.

| Submódulo | Conteúdo | Notebook |
|---|---|---|
| [Visão geral](04%20Otimizando%20LLMs%20com%20Fine%20Tuning/README.md) | Quando usar Fine Tuning vs RAG · comparativo de abordagens | — |
| [Dataset](04%20Otimizando%20LLMs%20com%20Fine%20Tuning/01%20Dataset/README.md) | Preparação de dados no formato JSONL para OpenAI e BERT | `dataset-prep.ipynb` · `dataset-prep-bert.ipynb` |
| [OpenAI](04%20Otimizando%20LLMs%20com%20Fine%20Tuning/02%20OpenIA/README.md) | Fine tuning via API da OpenAI (gpt-3.5-turbo) | `openia_fine_tuning.ipynb` |
| [AWS Bedrock](04%20Otimizando%20LLMs%20com%20Fine%20Tuning/03%20AWS%20Bedrock/readme.md) | Fine tuning com Llama 2 no Amazon Bedrock | `aws_bedrock_fine_tuning.ipynb` |
| [BERT (Google Colab)](04%20Otimizando%20LLMs%20com%20Fine%20Tuning/04%20Alternativas%20aos%20LLMs%20-%20Google%20Colab%20Bert/readme.md) | Fine tuning de modelo menor (BERT) para classificação de texto | `fining_tuning_bert.ipynb` |

**Stack:** Python · OpenAI API · AWS Bedrock · HuggingFace Transformers · PyTorch

---

### 05 — Agentes de IA

**Agentes:** LLMs com capacidade de raciocinar, planejar e executar ações encadeadas usando ferramentas externas (internet, APIs, arquivos). Inclui arquiteturas de multi-agentes.

| Submódulo | Conteúdo |
|---|---|
| [Introdução](05%20Agentes%20de%20IA/01%20Introdução/README.md) | O que são agentes · ciclo Percepção→Raciocínio→Ação · multi-agentes · frameworks |
| [CrewAI](05%20Agentes%20de%20IA/02%20CrewAI/README.md) | Agência de análise de ações com 5 agentes: Customer Manager, Stock Price Analyst, News Analyst, Chief Analyst, Newsletter Copywriter |
| [AutoGen Studio](05%20Agentes%20de%20IA/03%20AutoGen%20Studio/README.md) | Interface low-code da Microsoft para criar e testar workflows de multi-agentes com exportação para código Python |

**Projeto CrewAI:** multi-agente que analisa preços de ações (Yahoo Finance), notícias (DuckDuckGo) e gera newsletter com recomendação BUY/SELL/HOLD.

**Stack:** Python · CrewAI · AutoGen Studio · LangChain · yfinance · DuckDuckGoSearch · OpenAI

---

### 06 — Prompt Engineering

Técnicas para estruturar prompts e obter melhores respostas dos LLMs, tanto no uso diário via chat quanto programaticamente em aplicações.

**[README completo →](06%20Prompt%20Engineering/README.md)**

| Técnica | Contexto | Descrição |
|---|---|---|
| Zero-Shot | Chat | Instrução direta sem exemplos |
| Few-Shot | Chat | Exemplos do padrão de input/output |
| Chain of Thought | Chat | "Vamos pensar passo a passo" |
| CIDI | Chat + Código | Context · Instructions · Details · Input |
| RAG | Código | Base de conhecimento externa + embeddings |
| ReAct | Código | Reason + Act em loop — base dos agentes |

---

## Stack geral

| Categoria | Ferramentas |
|---|---|
| **LLMs** | OpenAI GPT-4o · GPT-3.5 · LLaMA 2 · BERT |
| **Frameworks de agentes** | CrewAI · AutoGen Studio |
| **Orquestração** | LangChain · LangGraph |
| **Bancos vetoriais** | ChromaDB · LanceDB |
| **Cloud** | AWS Bedrock · AWS S3 · AWS Lambda |
| **Embeddings** | OpenAI Embeddings · HuggingFace |
| **Busca** | DuckDuckGoSearch |
| **Dados financeiros** | yfinance |
| **Deploy** | Docker · FastAPI |
| **Ambiente** | Python 3.11+ · Jupyter Lab |

---

## Como usar

```bash
# Clone o repositório
git clone <url-do-repo>
cd "ia para devs"

# Instale as dependências
pip install -r requirements.txt

# Abra o Jupyter Lab
jupyter lab
```

> Lembre de criar um arquivo `.env` com suas chaves de API antes de rodar os notebooks:
> ```
> OPENAI_API_KEY=sk-...
> AWS_ACCESS_KEY_ID=...
> AWS_SECRET_ACCESS_KEY=...
> ```

---

## Formação

**[IA para Devs — Rocketseat](https://app.rocketseat.com.br/jornada/ia-para-devs/visao-geral)**

> ~28h de conteúdo · 151 aulas · Nível intermediário
