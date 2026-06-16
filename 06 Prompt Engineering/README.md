# Prompt Engineering

## O que é este módulo

Módulo dedicado às técnicas de **Prompt Engineering**: como estruturar mensagens para LLMs de forma a obter respostas mais precisas, contextualizadas e úteis — tanto no uso diário via chat quanto programaticamente em aplicações.

---

## O que é Prompt Engineering

> **Definição formal:** o processo de estruturação de uma instrução que pode ser interpretada e compreendida por um modelo de IA generativa.

**Na prática:**
- **Prompt** = a mensagem que você manda para um ChatGPT, Claude, Gemini, etc.
- **Engineering** = aplicar uma estrutura ou técnica a essa mensagem para obter respostas melhores

**Analogia com o Google:**

```
Busca ruim:   "qual é o melhor tipo de saque no tênis, pinpoint ou plataforma?"
              → resultado vago, muitas páginas irrelevantes

Busca boa:    "tênis saque pinpoint x saque plataforma diferenças"
              → resultado direto e preciso
```

Prompt Engineering é exatamente isso — a mesma intuição que você já usa para buscar no Google, aplicada à comunicação com LLMs.

---

## Dois contextos de uso

```
┌─────────────────────────────────────────────────────────────┐
│                  TÉCNICAS DE PROMPT                         │
│                                                             │
│  VIA CHAT (uso direto)       PROGRAMÁTICO (em aplicações)  │
│  ─────────────────────       ──────────────────────────     │
│  • Zero-Shot Prompt          • CIDI (também funciona aqui) │
│  • Few-Shot Prompt           • Tree of Thoughts            │
│  • Chain of Thought (CoT)    • RAG                         │
│  • CIDI                      • ReAct Prompt                │
│                                                             │
│  Ferramentas: ChatGPT,       Ferramentas: Python,          │
│  Gemini, Claude              LangChain, OpenAI API         │
└─────────────────────────────────────────────────────────────┘
```

---

## Técnicas via Chat

### 1. Zero-Shot Prompt

Instrui o modelo diretamente, **sem fornecer exemplos**. Funciona bem para tarefas simples e bem definidas.

**Estrutura:**
```
[Instrução clara]
[Rótulo do campo de entrada]: [valor]
[Rótulo do campo de saída]:
```

**Exemplo — análise de sentimento:**
```
Classifique a mensagem como positivo, negativo ou neutro.

Mensagem: O produto é bom, mas tive muita dificuldade de utilizar.

Classificação:
```

> O modelo responde diretamente com a classificação. O segredo é deixar explícito qual é o output esperado — aqui, o rótulo "Classificação:" no final deixa claro o que você quer de volta.

---

### 2. Few-Shot Prompt

Fornece **alguns exemplos** (shots) do padrão de resposta desejado antes de fazer a pergunta real. Útil quando o Zero-Shot não produz o resultado esperado ou quando a tarefa tem nuances específicas.

**Estrutura:**
```
[Instrução]

[Exemplo 1 - input]: [valor]
[Exemplo 1 - output]: [valor]

[Exemplo 2 - input]: [valor]
[Exemplo 2 - output]: [valor]

[Input real]: [valor]
[Output]:
```

**Exemplo — classificação com exemplos:**
```
Classificação de acordo com os exemplos abaixo:

Mensagem: O produto é horrível, não recomendo.
Classificação: Negativa

Mensagem: Gostei do produto, apesar de quebrar rapidamente.
Classificação: Positiva

Mensagem: Apesar de barato, o produto é mediano.
Classificação:
```

> Os exemplos ensinam ao modelo a lógica de classificação específica que você quer. No terceiro caso, sem exemplos ele poderia classificar como "Negativa" (por "mediano"), mas com os exemplos ele entende que "apesar de X" indica positividade relativa.

---

### 3. Chain of Thought (CoT)

Técnica que faz o modelo **raciocinar passo a passo**, melhorando a performance em tarefas que requerem múltiplas etapas de raciocínio (matemática, lógica, planejamento).

**Forma simples — adicionar a frase mágica:**
```
[Problema ou pergunta]

Vamos pensar passo a passo.
```

**Por que funciona?** Pesquisas publicadas no arXiv mostram que forçar o modelo a detalhar o raciocínio intermediário reduz erros — ele se "compromete" com cada etapa antes de chegar à conclusão.

**Exemplo com problema de lógica:**
```
Fui ao mercado e comprei 10 maçãs. Dei 2 ao vizinho e 2 ao reparador.
Fui de volta e comprei mais 5 maçãs. Comi uma.
Quantas maçãs sobraram?

Vamos pensar passo a passo.
```

**Resposta esperada (com CoT):**
```
1. Comprei 10 maçãs → total: 10
2. Dei 2 ao vizinho → total: 8
3. Dei 2 ao reparador → total: 6
4. Comprei mais 5 → total: 11
5. Comi 1 → total: 10

Sobraram 10 maçãs.
```

**CoT aplicado a problemas práticos:**
```
Defina uma arquitetura ideal para minha aplicação web com integração ao ChatGPT na AWS.
Pense passo a passo.
```

O modelo vai estruturar: escolha de região → serviços necessários → camadas (frontend, backend, IA) → considerações de custo e segurança.

**Few-Shot + CoT combinados:**

Quando você dá exemplos com passo a passo incluído, o modelo aprende tanto o padrão de resposta quanto o raciocínio esperado:

```
Seguindo minhas preferências anteriores de arquitetura cloud para mobile:
AWS Amplify + API Gateway + Lambda + S3

Defina uma arquitetura para aplicação web com integração ao ChatGPT.
Pense passo a passo.
```

> O modelo já sabe que sua preferência é AWS e aplica isso na nova arquitetura (DynamoDB, Lambda, API GraphQL), sem que você precise repetir essa preferência.

---

### 4. CIDI (Context · Instructions · Details · Input)

Framework estruturado em quatro partes que combina definição de papel, instruções de output e detalhes de restrição antes do input real. Funciona tanto no chat quanto programaticamente.

```
┌──────────────────────────────────────────────────────┐
│  C — CONTEXT      Qual é o papel do modelo?          │
│                   "Você é um chefe de cozinha"        │
│                                                       │
│  I — INSTRUCTIONS O que ele deve fazer?              │
│                   "Você receberá uma lista de        │
│                    ingredientes. Construa uma receita │
│                    passo a passo com quantidades."    │
│                                                       │
│  D — DETAILS      Restrições e detalhes específicos  │
│                   "Não é necessário usar todos os    │
│                    ingredientes."                     │
│                   "Faça uma receita saudável."        │
│                                                       │
│  I — INPUT        O dado real que você está enviando │
│                   "Ingredientes: ovo, aveia, leite,  │
│                    mel, banana, morango, bacon..."    │
└──────────────────────────────────────────────────────┘
```

**Exemplo completo:**
```
[CONTEXT]
Você é um chefe de cozinha.

[INSTRUCTIONS]
Você irá receber uma lista de ingredientes.
Construa uma receita passo a passo com quantidades e instruções de preparo.
Não é necessário utilizar todos os ingredientes.

[DETAILS]
Faça uma receita saudável que leve até 20 minutos de preparo.

[INPUT]
Ingredientes: ovo, aveia, leite, mel, banana, morango, bacon,
manteiga, pão, pão de queijo, tapioca, iogurte, queijo, presunto.
```

> **Por que CIDI funciona?** Ele "calibra" o modelo em três dimensões antes de receber o input: (1) quem ele deve ser (Context), (2) o que deve fazer e como estruturar a saída (Instructions), e (3) restrições adicionais (Details). O modelo não precisa inferir nada — você definiu tudo.

**Diferença entre CIDI, Few-Shot e CoT:**

| Técnica | Como direciona o modelo | Melhor para |
|---|---|---|
| **Few-Shot** | Exemplos do padrão de resposta | Classificação, formatação específica |
| **CoT** | Pede raciocínio explícito por etapas | Matemática, lógica, planejamento |
| **CIDI** | Define papel + estrutura do output + restrições | Tarefas com persona, instruções complexas de formato |

---

## Técnicas Programáticas

### CIDI na plataforma OpenAI (Playground)

Acesse: [platform.openai.com](https://platform.openai.com) → **Playground**

Na interface, o CIDI se mapeia diretamente para os campos disponíveis:

```
Playground
├── SYSTEM (campo de sistema)
│   → Context + Instructions do CIDI
│   → Ficam ocultos do usuário final
│
├── USER (mensagem do usuário)
│   → Details + Input do CIDI
│   → O que o usuário digita
│
└── ASSISTANT (resposta)
    → Output gerado pelo modelo
```

**Vantagem programática:** o Context e as Instructions ficam no `system` — o usuário da sua aplicação nunca vê essa parte, só interage com o campo de input. Você protege a lógica de negócio e a persona do modelo.

**Parâmetros importantes do Playground:**

| Parâmetro | O que controla | Dica de uso |
|---|---|---|
| **Model** | Qual LLM usar (gpt-4o, gpt-4o-mini, etc.) | gpt-4o-mini custa menos e é rápido |
| **Temperature** | Criatividade/aleatoriedade da resposta (0 a 2) | 0 = determinístico; 1+ = criativo |
| **Max tokens** | Tamanho máximo da resposta | Controla custo e comprimento do output |
| **Response format** | Texto ou JSON Object | Use JSON para integração com código |
| **Top P** | Diversidade de vocabulário | Ajuste fino junto com temperature |

> **Custo:** o modelo cobra por **tokens** (aproximadamente 1 token ≈ 0,75 palavra). Você paga pelos tokens enviados (input) e pelos recebidos (output). $5 de crédito dá bastante uso para testes.

---

### RAG — Retrieval Augmented Generation

Técnica programática que fornece ao LLM uma **base de conhecimento externa** para responder perguntas — superando a limitação do conhecimento do treinamento.

**Analogia:**
```
Sem RAG:
  Pergunta → [LLM com conhecimento do treinamento] → Resposta genérica

Com RAG:
  Pergunta + [Base de conhecimento (PDF, docs, banco de dados)]
           → [LLM usa o documento para responder] → Resposta específica e precisa
```

**Como funciona:**
```
Documento (PDF, texto, etc.)
        │
        ▼
   Fragmentação em chunks
        │
        ▼
   Embeddings (vetores numéricos)
        │
        ▼
   Banco vetorial (Pinecone, ChromaDB, etc.)
        │
   Pergunta do usuário
        │
        ▼
   Busca semântica no banco vetorial
        │
        ▼
   Chunks relevantes recuperados
        │
        ▼
   LLM recebe: pergunta + chunks relevantes
        │
        ▼
   Resposta baseada no documento
```

**Ferramentas necessárias para implementar RAG:**
- Python
- LangChain (orquestração)
- OpenAI API / LLaMA (modelo)
- Banco vetorial: Pinecone, ChromaDB, Chroma, Redis VectorSearch, MongoDB VectorSearch

> RAG é abordado em detalhes no módulo "Otimizando LLMs com RAG" deste curso. Aqui é apenas a introdução conceitual.

**Ferramenta low-code para testar RAG:** [askpdf.com](https://askpdf.com) (ou similar) — faz upload de PDF e permite perguntas via chat sem programar.

---

### ReAct Prompt (Reason + Act)

Padrão de prompt que simula raciocínio e ação em loop, base dos **agentes de IA**. O modelo alterna entre "pensar" (Reason) e "agir" (Act) em ciclos encadeados de prompts.

**O ciclo ReAct:**

```
Tarefa principal
      │
      ▼
┌─────────────────────────────────────────────┐
│  PROMPT 1: "O que você faria primeiro       │
│             para resolver isso?"            │
│                    │                        │
│                    ▼                        │
│            [Pensamento do modelo]           │
│                    │                        │
│  PROMPT 2: "Qual ação você tomaria para     │
│             executar esse primeiro passo?"  │
│                    │                        │
│                    ▼                        │
│            [Ação do modelo]                 │
│                    │                        │
│  PROMPT 3: "Com base nessa ação, qual é     │
│             o próximo passo?"               │
│                    │                        │
│                    ▼                        │
│            (loop até resolver a tarefa)     │
└─────────────────────────────────────────────┘
      │
      ▼
  Resultado final
```

**Exemplo prático — análise de ações da Apple:**

```
# Prompt 1 (Reason)
Você é um especialista em processos.
Com o input abaixo, qual seria o primeiro passo para começar essa tarefa?

Input: Preciso avaliar as ações da Apple.

# Output do modelo → "Primeiro, definir o escopo da análise: 
#   período, métricas financeiras relevantes..."

# Prompt 2 (Act) — usa o output anterior
Você tem acesso a ferramentas de web e outras.
Qual seria a primeira ação a ser tomada para o processo abaixo?

[Colar o processo que o modelo definiu no passo anterior]

# Output → modelo decide buscar dados, fazer perguntas ao usuário, etc.

# ... e assim sucessivamente
```

> **Importante:** ReAct não é algo que você faz manualmente — exige programação. Cada "loop" é uma chamada ao modelo. Frameworks como CrewAI e AutoGen implementam o ReAct por baixo dos panos automaticamente. O que você viu nos módulos anteriores de agentes **é** ReAct sendo executado.

**Comparativo das técnicas programáticas:**

| Técnica | Complexidade | Capacidade | Quando usar |
|---|---|---|---|
| **CIDI** | Baixa | Média | Calibrar persona e formato do output |
| **RAG** | Média-Alta | Alta | Responder com base em documentos/dados próprios |
| **ReAct** | Alta | Muito Alta | Agentes autônomos que executam tarefas complexas |

---

## Carreira em Prompt Engineering

### A perspectiva honesta

Saber escrever bons prompts é importante, mas **não é suficiente para uma carreira sólida em IA**. As razões:

1. **Zero-Shot e Few-Shot** vieram de métodos de treinamento de ML (Zero-Shot Learning, Few-Shot Learning) — quem entende IA de verdade usa isso de forma mais eficaz
2. **RAG** exige Python, LangChain, embeddings, banco vetorial — é engenharia, não só redação
3. **ReAct/Agentes** exige saber orquestrar frameworks (CrewAI, AutoGen), definir arquitetura, fazer deploy
4. As vagas que persistem são do tipo **"ML Engineer / LLM Engineer"**, não "Prompt Engineer"

### O que de fato diferencia profissionais

```
Apenas Prompt Engineering
        │  escreve prompts manuais no chat
        │  útil, mas pouco diferencial
        ▼

Prompt Engineering + Desenvolvimento
        │  sabe implementar RAG programaticamente
        │  sabe usar CrewAI, AutoGen, LangChain
        │  sabe fazer deploy de soluções
        ▼

Stack completo de LLM Engineering
        │  banco vetorial (Pinecone, Chroma, MongoDB VS)
        │  embeddings e fine-tuning
        │  arquitetura cloud para IA
        │  prompt engineering como uma das ferramentas
        ▼
   Carreira sólida e de alto valor
```

### A frase que resume

> *"A IA não vai substituir o seu trabalho. Mas alguém que sabe usar IA, com certeza vai substituir aquele que não sabe usar IA."*

Isso vale para **qualquer área** — marketing, programação, design, jurídico. Quem domina o uso diário de IA produz mais e melhor.

---

## Uso diário — dicas práticas

### Para geração de código

**Template básico:**
```
[Instrução do que você quer fazer]

[nome-do-arquivo.js]:
```código completo do arquivo```

[função específica que quer modificar]:
```trecho específico```
```

**Exemplo real:**
```
Quero criar uma função de refreshToken para quando chamo minha API
e obtenho o resultado.

background.js:
```
// cole aqui o conteúdo completo do arquivo
```
```

**Por que funciona bem:**
- As três crases mudam a formatação — o modelo entende que é código, não texto
- Informar o nome do arquivo (`background.js`) dá contexto do tipo de arquivo
- Colar o arquivo inteiro permite que o modelo entenda dependências e evite conflitos

**Para múltiplos arquivos relacionados:**
```
Quero utilizar o JWT que veio da autenticação do login para salvar
no storage, e também utilizá-lo no background.js.

login.js:
```
[conteúdo completo]
```

background.js:
```
[conteúdo completo]
```
```

### Estratégia de múltiplos modelos

| Modelo | Quando usar | Custo |
|---|---|---|
| **GPT-4o** | Raciocínio complexo, arquitetura, análise | Pago |
| **GPT-4o-mini** | Tarefas simples, classificação, resumo | Baixo |
| **GPT-3.5 (grátis)** | Consultas rápidas, geração simples | Grátis |
| **Claude (Anthropic)** | Programação, análise de código longo | Grátis/Pago |

> **Dica prática:** use GPT e Claude abertos simultaneamente. Quando um falha ou dá uma resposta medíocre, mande para o outro. Cada modelo tem pontos fortes diferentes, especialmente em programação.

---

## Mapa completo das técnicas

```
PROMPT ENGINEERING
│
├── VIA CHAT
│   ├── Zero-Shot    → instrução direta, sem exemplos
│   ├── Few-Shot     → exemplos de input/output
│   ├── Chain of Thought → "vamos pensar passo a passo"
│   └── CIDI         → Context + Instructions + Details + Input
│
└── PROGRAMÁTICO
    ├── CIDI         → system message + user message (Playground/API)
    ├── RAG          → base de conhecimento externa + embeddings
    │                  Python + LangChain + banco vetorial
    └── ReAct        → Reason + Act em loop encadeado
                       base dos agentes de IA (CrewAI, AutoGen)
```
