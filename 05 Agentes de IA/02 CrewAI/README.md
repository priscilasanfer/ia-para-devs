# CrewAI — Construindo Multi-Agentes de IA

## O que é este módulo

Implementação prática de um sistema multi-agente usando o **CrewAI**, framework open source brasileiro para orquestração de agentes de IA. O projeto de ponta a ponta constrói uma **agência de análise de ações**: múltiplos agentes especializados colaboram para analisar preços, notícias e gerar uma newsletter com recomendação de compra, venda ou manutenção de ações.

---

## Pré-requisitos

- Conta na OpenAI com chave de API ([platform.openai.com](https://platform.openai.com))
- Python 3.10+
- Jupyter Notebook

---

## Instalação de dependências

```bash
pip install crewai==0.28.8
pip install crewai-tools==0.1.6
pip install langchain==0.1.20
pip install langchain-community==0.0.38
pip install langchain-openai==0.1.7
pip install duckduckgo-search==5.3.1b1
pip install yfinance
```

> **O que cada biblioteca faz:**
>
> | Biblioteca | Função |
> |---|---|
> | `crewai` | Framework principal: Agent, Task, Crew, Process |
> | `crewai-tools` | Ferramentas prontas do CrewAI (ex: CSVSearchTool) |
> | `langchain` | Ecossistema de ferramentas para GenAI (RAG, embeddings, etc.) |
> | `langchain-community` | Integrações da comunidade Langchain |
> | `langchain-openai` | Integração Langchain com OpenAI |
> | `duckduckgo-search` | Busca na internet gratuita |
> | `yfinance` | Dados históricos de ações do Yahoo Finance |

---

## Os três pilares do CrewAI

```
┌─────────────────────────────────────────────────────────┐
│                    CREW AI                              │
│                                                         │
│  ┌───────────┐   ┌───────────┐   ┌───────────────────┐  │
│  │  AGENT    │   │   TASK    │   │      TOOLS        │  │
│  │           │   │           │   │                   │  │
│  │ role      │   │description│   │ CrewAI built-in   │  │
│  │ goal      │   │expected   │   │ Langchain tools   │  │
│  │ backstory │   │ output    │   │ Funções custom    │  │
│  │ llm       │   │ agent     │   │                   │  │
│  │ tools     │   │ context   │   │                   │  │
│  │ memory    │   │ tools     │   │                   │  │
│  └───────────┘   └───────────┘   └───────────────────┘  │
│                        │                                │
│                        ▼                                │
│  ┌────────────────────────────────────────────────────┐  │
│  │                   CREW                             │  │
│  │  agents=[...]  tasks=[...]  process=Process.XXX    │  │
│  │  result = crew.kickoff(inputs={"topic": "..."})    │  │
│  └────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

---

## Parte 1 — Exemplo introdutório: equipe de escrita de artigos

### Arquitetura da solução

```
Input: tópico do artigo
        │
        ▼
┌───────────────┐     ┌───────────────┐     ┌───────────────┐
│   PLANNER     │ ──► │    WRITER     │ ──► │    EDITOR     │
│               │     │               │     │               │
│ Pesquisa e    │     │ Escreve o     │     │ Revisa e      │
│ planeja o     │     │ artigo com    │     │ alinha ao     │
│ conteúdo      │     │ base no plano │     │ estilo da org │
└───────────────┘     └───────────────┘     └───────────────┘
                                                    │
                                                    ▼
                                          Artigo finalizado
```

### Configuração da API

```python
import os
os.environ["OPENAI_API_KEY"] = "sk-..."  # sua chave da OpenAI
```

### Criando os agentes

Cada agente do CrewAI precisa, no mínimo, de três informações:

| Parâmetro | O que é | Exemplo |
|---|---|---|
| `role` | Papel do agente no grupo (curto e direto) | `"Content Planner"` |
| `goal` | Objetivo que ele precisa atingir | `"Plan engaging content about {topic}"` |
| `backstory` | Contexto mais detalhado sobre quem ele é e como age | Parágrafo descritivo |

```python
from crewai import Agent, Task, Crew

# Agente 1: Planejador
planner = Agent(
    role="Content Planner",
    goal="Plan engaging and factually accurate content about {topic}",
    backstory=(
        "You're working on planning a blog article about the topic: {topic}. "
        "You collect information that helps the audience learn something "
        "and make informed decisions. "
        "Your work is the basis for the Content Writer to write the article on this topic."
    ),
    allow_delegation=False,  # não pode delegar para outro agente
    verbose=True             # mostra o raciocínio passo a passo
)

# Agente 2: Escritor
writer = Agent(
    role="Content Writer",
    goal="Write insightful and factually accurate opinion piece about the topic: {topic}",
    backstory=(
        "You're working on writing an opinion about the topic: {topic}. "
        "You base your writing on the work of the Content Planner, who provides "
        "an outline and relevant context about the topic. "
        "You follow the direction of the outline as provided by the content planner. "
        "You also provide objective and impartial insights and back them with "
        "information provided by the content planner."
    ),
    allow_delegation=False,
    verbose=True
)

# Agente 3: Editor
editor = Agent(
    role="Editor",
    goal="Edit a given blog post to align with the writing style of the organization.",
    backstory=(
        "You are an editor that receives a blog post from the Content Writer. "
        "Your goal is to review the blog post to ensure that it follows the "
        "journal's best practices."
    ),
    allow_delegation=False,
    verbose=True
)
```

> **Por que `allow_delegation=False`?**
> Com `False`, o agente não pode repassar sua tarefa para outro agente — ele é obrigado a executá-la. Isso garante que cada agente faça exatamente o que foi projetado para fazer, sem atalhos.

### Criando as tasks

Cada task define o que um agente específico precisa executar e qual resultado se espera:

```python
# Task 1: Planejar o conteúdo
plan = Task(
    description=(
        "1. Prioritize the latest trends, key players, and noteworthy news on {topic}.\n"
        "2. Identify the target audience, considering their interests and pain points.\n"
        "3. Develop a detailed content outline including an introduction, key points, "
        "and a call to action.\n"
        "4. Include SEO keywords and relevant data or sources."
    ),
    expected_output=(
        "A comprehensive content plan document with an outline, "
        "audience analysis, SEO keywords, and resources."
    ),
    agent=planner,
)

# Task 2: Escrever o artigo
write = Task(
    description=(
        "1. Use the content plan to craft a compelling blog post on {topic}.\n"
        "2. Incorporate SEO keywords naturally.\n"
        "3. Sections/Subtitles are properly named in an engaging manner.\n"
        "4. Ensure the post is structured with an engaging introduction, "
        "insightful body, and a summarizing conclusion.\n"
        "5. Proofread for grammatical errors and alignment with the brand's voice."
    ),
    expected_output=(
        "A well-written blog post in markdown format, ready for publication, "
        "each section should have 2 or 3 paragraphs."
    ),
    agent=writer,
)

# Task 3: Editar o artigo
edit = Task(
    description="Proofread the given blog post for grammatical errors and alignment with the brand's voice.",
    expected_output=(
        "A well-written blog post in markdown format, ready for publication, "
        "each section should have 2 or 3 paragraphs."
    ),
    agent=editor,
)
```

### Criando a Crew e executando

```python
crew = Crew(
    agents=[planner, writer, editor],  # ordem de execução
    tasks=[plan, write, edit],          # ordem de execução
    verbose=2                           # nível de log detalhado
)

result = crew.kickoff(inputs={"topic": "Artificial Intelligence"})
```

> **O parâmetro `verbose` na Crew:**
> - `verbose=False` — sem logs
> - `verbose=True` — logs básicos de progresso
> - `verbose=2` — logs completos: mostra o raciocínio interno de cada agente, quais ferramentas usou, o que decidiu em cada etapa. Essencial durante o desenvolvimento para entender e depurar o comportamento.

### Exibindo o resultado formatado

```python
from IPython.display import Markdown, display
display(Markdown(result))
```

> **Nota sobre tools neste exemplo:** Nenhum dos agentes acessa a internet aqui — tudo é gerado com o conhecimento interno do GPT. Nas próximas seções, adicionamos ferramentas reais.

---

## Parte 2 — Projeto completo: agência de análise de ações

### O problema real → a solução com agentes

A analogia usada no curso é direta: imagine uma casa de análise de ações real, com pessoas em funções específicas. A solução com CrewAI replica exatamente esse time, substituindo pessoas por agentes.

```
EMPRESA REAL                          SISTEMA DE AGENTES
─────────────────────────────────────────────────────────
Atendente de CX                  →   Customer Manager Agent
Analista de ações                →   Stock Price Analyst Agent
Analista de cenário/notícias     →   News Analyst Agent
Analista chefe                   →   Chief Analyst Agent
Copywriter (newsletter)          →   Newsletter Copywriter Agent
```

### Fluxo completo da solução

```
Usuário informa o ticker (ex: "AAPL")
              │
              ▼
┌─────────────────────────┐
│  Customer Manager       │
│  Tool: CSVSearchTool    │
│  → Lê carteira do       │
│    cliente (arquivo CSV)│
└────────────┬────────────┘
             │ preço médio de compra
             ▼
┌─────────────────────────┐
│  Stock Price Analyst    │
│  Tool: yfinance         │
│  → Busca histórico de   │
│    preços (12 meses)    │
└────────────┬────────────┘
             │ relatório de tendência
             ▼
┌─────────────────────────┐
│  News Analyst           │
│  Tool: DuckDuckGo       │
│  → Busca notícias       │
│  → Gera índice Fear &   │
│    Greed (0-100)        │
└────────────┬────────────┘
             │ relatório de sentimento
             ▼
┌─────────────────────────┐
│  Chief Analyst          │
│  allow_delegation=True  │
│  context: [wallet,      │
│    price, news]         │
│  → Decide: BUY/SELL/HOLD│
└────────────┬────────────┘
             │ recomendação estruturada
             ▼
┌─────────────────────────┐
│  Newsletter Copywriter  │
│  → Escreve newsletter   │
│    de 6 parágrafos      │
└────────────┬────────────┘
             │
             ▼
         Newsletter final entregue ao usuário
```

### Instalação e imports

```python
# Instalação (executar uma vez)
# !pip install crewai==0.28.8 crewai-tools==0.1.6 langchain==0.1.20
# !pip install langchain-community==0.0.38 langchain-openai==0.1.7
# !pip install duckduckgo-search==5.3.1b1 yfinance

import os
from datetime import datetime, timedelta

from crewai import Agent, Task, Crew, Process
from crewai_tools import CSVSearchTool
from langchain.tools import Tool
from langchain_community.tools import DuckDuckGoSearchResults

os.environ["OPENAI_API_KEY"] = "sk-..."
```

### Agente 1 — Customer Manager

**Função:** primeiro ponto de contato. Acessa a carteira do cliente (arquivo CSV) e retorna o preço médio de compra das ações.

```python
from crewai_tools import CSVSearchTool

# Ferramenta: lê e pesquisa no arquivo CSV da carteira do cliente
csv_tool = CSVSearchTool(csv="carteira_cliente.csv")

customer_manager = Agent(
    role="Customer Manager",
    goal=(
        "Get the customer's stock portfolio from the provided CSV file "
        "and answer questions about their holdings."
    ),
    backstory=(
        "You are a customer relationship manager at a stock analysis firm. "
        "You have access to the customer's investment portfolio stored in a CSV file. "
        "You retrieve accurate information about the stocks they hold and their "
        "average purchase prices."
    ),
    tools=[csv_tool],
    memory=True,           # mantém contexto entre interações
    verbose=True,
    allow_delegation=False
)

get_customer_wallet = Task(
    description=(
        "Retrieve the customer's current stock portfolio from the CSV file. "
        "Find the ticker {ticket} and return the average purchase price."
    ),
    expected_output=(
        "The customer's average purchase price for the stock {ticket}."
    ),
    agent=customer_manager,
    tools=[csv_tool]
)
```

> **O parâmetro `memory=True` no Agent:**
>
> A memória no CrewAI permite que o agente "lembre" de interações anteriores dentro da mesma execução. Existem três tipos de memória:
>
> | Tipo | O que guarda | Duração |
> |---|---|---|
> | **Short-term** | Contexto da conversa atual | Durante a execução |
> | **Long-term** | Aprendizados entre execuções (usa banco de dados) | Persistente |
> | **Entity Memory** | Informações sobre entidades (pessoas, empresas, etc.) | Durante a execução |
>
> Com `memory=True`, o agente usa memória de curto prazo — ele não esquece o que já foi processado durante a execução do `crew.kickoff()`. Isso evita que ele repita chamadas desnecessárias a ferramentas ou perca o fio da conversa.

### Agente 2 — Stock Price Analyst

**Função:** busca o histórico de preços da ação no Yahoo Finance e identifica tendências.

```python
import yfinance as yf

def fetch_stock_price(ticket: str) -> str:
    """Busca histórico de preços da ação dos últimos 12 meses."""
    end_date = datetime.today()
    start_date = end_date - timedelta(days=365)

    stock = yf.Ticker(ticket)
    hist = stock.history(start=start_date, end=end_date)

    if hist.empty:
        return f"Nenhum dado encontrado para o ticker {ticket}."

    # Formata os dados para o agente consumir
    hist_str = hist[["Close"]].to_string()
    return f"Histórico de preços de fechamento para {ticket}:\n{hist_str}"

# Transforma a função Python em uma tool compatível com CrewAI/Langchain
get_stock_price = Tool(
    name="get_stock_price",
    description=(
        "Use this tool to retrieve the historical stock price for a given ticker. "
        "Input: stock ticker symbol (e.g., 'AAPL'). "
        "Output: closing price history for the last 12 months."
    ),
    func=fetch_stock_price
)

stock_price_analyst = Agent(
    role="Senior Stock Price Analyst",
    goal=(
        "Analyze the stock price history of {ticket} and identify price trends, "
        "support/resistance levels, and overall momentum."
    ),
    backstory=(
        "You are a senior stock price analyst with 10 years of experience in "
        "technical analysis. You specialize in identifying trends and patterns "
        "in stock price data to help investors make informed decisions."
    ),
    tools=[get_stock_price],
    verbose=True,
    allow_delegation=False
)

get_stock_price_task = Task(
    description=(
        "Analyze the stock price history for {ticket} over the last 12 months. "
        "Identify key trends, price patterns, and provide a technical analysis summary."
    ),
    expected_output=(
        "A detailed stock price trend report including: current price, "
        "52-week high/low, trend direction (bullish/bearish/sideways), "
        "and key technical insights."
    ),
    agent=stock_price_analyst,
    tools=[get_stock_price]
)
```

### Agente 3 — News Analyst

**Função:** busca notícias recentes sobre a ação e gera um índice de sentimento de mercado (Fear & Greed).

```python
from langchain_community.tools import DuckDuckGoSearchResults

# Ferramenta de busca na internet (gratuita)
search_tool = DuckDuckGoSearchResults(backend="news", num_results=10)

# ATENÇÃO — Warning conhecido:
# Expected type 'list[BaseTool] | None', got 'list[DuckDuckGoSearchResults]' instead
# Isso ocorre porque DuckDuckGoSearchResults herda de BaseTool mas o type checker
# do CrewAI não reconhece automaticamente. O código funciona normalmente —
# é um falso positivo do linter. Para suprimir, faça o cast:
# tools=[search_tool]  # type: ignore

def get_news(ticket: str) -> str:
    """Busca notícias recentes sobre a empresa."""
    results = search_tool.run(f"{ticket} stock news market analysis")
    return results

news_tool = Tool(
    name="get_news",
    description=(
        "Search for the latest news and market analysis for a given stock ticker. "
        "Input: stock ticker or company name. "
        "Output: recent news articles and market commentary."
    ),
    func=get_news
)

news_analyst = Agent(
    role="Stock News Analyst",
    goal=(
        "Analyze market news and sentiment for {ticket}. "
        "Generate a concise news summary and a Fear & Greed index (0-100) "
        "reflecting current market sentiment."
    ),
    backstory=(
        "You are a market news analyst specialized in sentiment analysis. "
        "You aggregate news from multiple sources and translate market mood "
        "into a quantifiable Fear & Greed index:\n"
        "0-25: Extreme Fear\n"
        "26-50: Fear\n"
        "51-75: Greed\n"
        "76-100: Extreme Greed\n"
        "Your analysis helps investors understand the emotional state of the market."
    ),
    tools=[news_tool],
    verbose=True,
    allow_delegation=False
)

get_news_task = Task(
    description=(
        "Search for the latest news about {ticket}. "
        "Summarize the most relevant news and assign a Fear & Greed score (0-100) "
        "based on overall market sentiment. Consider the credibility of news sources."
    ),
    expected_output=(
        "A news summary report with:\n"
        "- Top 5 most relevant news headlines and brief summaries\n"
        "- Overall sentiment analysis\n"
        "- Fear & Greed index score (0-100) with justification"
    ),
    agent=news_analyst,
    tools=[news_tool]
)
```

> **O que é o índice Fear & Greed?**
>
> É uma métrica que mede o sentimento coletivo do mercado em relação a um ativo. Originalmente desenvolvido pela CNN Money, varia de 0 (Medo Extremo) a 100 (Ganância Extrema). No contexto deste agente, é calculado pelo próprio LLM com base nas notícias coletadas — não é o índice oficial da CNN, mas uma aproximação semântica feita pelo modelo.

### Agente 4 — Chief Analyst (Analista Chefe)

**Função:** consolida todas as informações anteriores e emite a recomendação final: **BUY**, **SELL** ou **HOLD**.

```python
stock_recommender = Agent(
    role="Chief Stock Analyst",
    goal=(
        "Get data from the customer's currently held stocks, "
        "the provided stock price trends, and the stock news "
        "to provide a recommendation: buy, sell, or hold the stock."
    ),
    backstory=(
        "You are the leader of the stock analyst team with over 20 years "
        "of experience in investment analysis. "
        "You have a great track record in stock recommendation. "
        "With all the information from your team, you are able to provide "
        "the best recommendation for the customer to achieve maximum value creation."
    ),
    verbose=True,
    allow_delegation=True   # pode retornar informação para agentes anteriores
)

recommend_stock = Task(
    description=(
        "Use the stock price trend report, the stock news report, and the "
        "customer's mean purchase price for the ticket {ticket} to provide "
        "a recommendation: buy, sell, or hold.\n\n"
        "If the previous reports are not well provided, "
        "delegate back to the specific analyst to redo the task."
    ),
    expected_output=(
        "A brief recommendation paragraph using the following format:\n\n"
        "**Summary:** [2-3 sentences summarizing the overall situation]\n\n"
        "**Reasons:** [bullet points with key reasons for the recommendation]\n\n"
        "**Recommendation:** BUY / SELL / HOLD"
    ),
    agent=stock_recommender,
    context=[get_customer_wallet, get_stock_price_task, get_news_task]  # dependências
)
```

> **`allow_delegation=True` no analista chefe:**
>
> Diferente dos outros agentes que têm `allow_delegation=False`, o analista chefe **pode** retornar tarefas para agentes anteriores se as informações estiverem incompletas ou inadequadas. Como LLMs são generativos e nem sempre produzem o mesmo output, esse mecanismo garante uma rede de segurança: o chefe pode pedir ao analista de preços ou de notícias para refazer o trabalho antes de emitir a recomendação final.

> **O parâmetro `context` na Task:**
>
> `context` é uma lista de tasks anteriores cujos outputs são passados automaticamente para esta task. O analista chefe precisa das três informações (carteira, preços, notícias) para tomar sua decisão — ao invés de reprocessar tudo, ele recebe o resultado já calculado pelos agentes anteriores.

### Agente 5 — Newsletter Copywriter

**Função:** transforma a recomendação técnica em uma newsletter clara e envolvente para o cliente.

```python
copywriter = Agent(
    role="Newsletter Copywriter",
    goal=(
        "Write a compelling and informative newsletter based on the stock "
        "analysis reports and the chief analyst's recommendation."
    ),
    backstory=(
        "You are an experienced financial copywriter who excels at translating "
        "complex financial analysis into clear, engaging content for retail investors. "
        "You write newsletters that are informative yet accessible."
    ),
    verbose=True,
    allow_delegation=False
)

write_newsletter = Task(
    description=(
        "Using the stock price report, news report, and the chief analyst's recommendation "
        "for {ticket}, write an informative newsletter.\n\n"
        "The newsletter must have exactly 6 paragraphs:\n"
        "1. Introduction and context\n"
        "2. Stock price analysis summary\n"
        "3. News and market sentiment summary\n"
        "4. Key risks to consider\n"
        "5. The recommendation with justification\n"
        "6. Closing and call to action"
    ),
    expected_output=(
        "A professional newsletter with 6 paragraphs, written in clear language "
        "accessible to retail investors. Include the final recommendation "
        "(BUY/SELL/HOLD) prominently."
    ),
    agent=copywriter,
    context=[get_customer_wallet, get_stock_price_task, get_news_task, recommend_stock]
)
```

### Montando a Crew e executando

```python
crew = Crew(
    agents=[
        customer_manager,
        stock_price_analyst,
        news_analyst,
        stock_recommender,
        copywriter
    ],
    tasks=[
        get_customer_wallet,
        get_stock_price_task,
        get_news_task,
        recommend_stock,
        write_newsletter
    ],
    process=Process.sequential,  # execução em sequência (padrão)
    verbose=2
)

result = crew.kickoff(inputs={"ticket": "AAPL"})

from IPython.display import Markdown, display
display(Markdown(result))
```

---

## Conceitos-chave explicados

### Tools: no agente ou na task?

```
Opção A: tool setada no AGENTE
┌──────────────────────────────────────────────────────┐
│ Agent(tools=[search_tool])                           │
│                                                      │
│ O agente pode usar a ferramenta em QUALQUER task     │
│ que ele executar. Risco: usar a tool errada em uma   │
│ task que não precisava dela.                         │
└──────────────────────────────────────────────────────┘

Opção B: tool setada na TASK
┌──────────────────────────────────────────────────────┐
│ Task(tools=[search_tool])                            │
│                                                      │
│ O agente só pode usar a ferramenta NESSA task        │
│ específica. Mais seguro quando o agente tem          │
│ múltiplas tasks com propósitos diferentes.           │
└──────────────────────────────────────────────────────┘
```

**Recomendação:** se cada agente executa apenas uma task (padrão ideal no CrewAI), pode setar no agente. Se um agente executa múltiplas tasks com funções distintas, prefira setar na task para evitar uso acidental da ferramenta errada.

### CrewAI vs Langchain

Esses dois frameworks **se complementam**, não competem:

| Framework | Foco principal | Quando usar |
|---|---|---|
| **CrewAI** | Orquestração de agentes | Criar agentes, definir papéis, montar crews |
| **Langchain** | Ferramentas e chains | RAG, embeddings, ferramentas prontas (busca, CSV, SQL) |

O CrewAI usa Langchain por baixo dos panos e aceita qualquer ferramenta do ecossistema Langchain diretamente.

### Process.sequential vs Process.hierarchical

| Process | Como funciona | Quando usar |
|---|---|---|
| `Process.sequential` | Agentes executam em ordem, um por vez | Tarefas com dependência linear (A → B → C) |
| `Process.hierarchical` | Um agente "manager" distribui e orquestra os outros | Tarefas paralelas ou quando precisa de controle dinâmico |

### Parâmetros descontinuados no Crew

> **Atenção:** os parâmetros `full_output` e `max_iter` sofreram mudanças entre versões do CrewAI:
>
> | Parâmetro | Status | Alternativa |
> |---|---|---|
> | `full_output` | Descontinuado (removido nas versões recentes) | O resultado agora é sempre o output da última task. Para outputs intermediários, acesse `task.output` de cada task individualmente. |
> | `max_iter` | Movido para o `Agent`, não mais no `Crew` | `Agent(max_iter=15)` — define o número máximo de iterações que o agente faz antes de forçar uma resposta |
>
> Verifique a versão instalada e a documentação oficial em [docs.crewai.com](https://docs.crewai.com) caso encontre erros relacionados a esses parâmetros.

---

## Comparativo: agente básico vs agente com tools

| Característica | Sem tools (Parte 1) | Com tools (Parte 2) |
|---|---|---|
| **Fonte de dados** | Conhecimento do LLM | Internet, CSV, Yahoo Finance |
| **Atualidade** | Limitado ao treinamento | Dados em tempo real |
| **Precisão** | Genérica | Baseada em dados reais |
| **Custo** | Menor (menos tokens) | Maior (chamadas extras) |
| **Complexidade** | Baixa | Média-alta |
| **Caso de uso ideal** | Geração de texto criativo | Análise de dados reais |

---

## Fluxo completo do módulo

```
Problema: LLM responde de forma genérica sobre ações
                    │
                    ▼
         Solução: Multi-agentes com CrewAI
                    │
         ┌──────────┴──────────────┐
         ▼                         ▼
   Agentes simples            Agentes com tools
   (Planner/Writer/Editor)    (Customer/Price/News/Chief/Copy)
         │                         │
         ▼                         ▼
   crew.kickoff(topic=...)    crew.kickoff(ticket="AAPL")
         │                         │
         └──────────┬──────────────┘
                    ▼
             Newsletter com recomendação
             BUY / SELL / HOLD
             baseada em dados reais
```
