# Agentes de IA — Introdução

## O que é este módulo

Este módulo apresenta o conceito de **agentes de IA**: o próximo nível no uso de LLMs. Em vez de fazer perguntas simples a um modelo e receber respostas genéricas, os agentes permitem que o LLM raciocine, planeje e execute tarefas encadeadas de forma autônoma — podendo usar ferramentas externas, acessar a internet, chamar APIs e até delegar trabalho para outros agentes.

---

## O problema que os agentes resolvem

Considere esta pergunta feita diretamente a um LLM:

```
"O que você acha sobre as ações da Apple?"
```

O modelo responde com uma análise **genérica**, baseada apenas no conhecimento do seu treinamento — sem dados atuais, sem contexto de concorrentes, sem análise de sentimento de notícias recentes.

Para obter uma resposta de qualidade, o usuário precisa fazer uma série de interações manuais:

```
1. "Faça uma análise baseada nos últimos preços e resultados da Apple."
2. "Agora considere os concorrentes da Apple e o impacto que têm nas ações."
3. "Analise o sentimento das últimas notícias sobre a empresa."
...
```

Isso funciona, mas **depende de você fazer toda essa orquestração manualmente**. Os agentes de IA automatizam exatamente esse processo.

---

## O que são Agentes de IA

> **Agente de IA** é quando você fornece ao LLM a capacidade de interagir consigo mesmo — de forma estruturada e com base em regras definidas — para produzir uma resposta melhor do que faria em uma única chamada.

O agente não te responde com uma frase simples. Ele **raciocina** sobre a tarefa, divide em subtarefas, usa ferramentas disponíveis e chega a uma conclusão mais rica.

### Ciclo de funcionamento de um agente

```
┌─────────────────────────────────────────────────────────┐
│                   CICLO DO AGENTE                       │
│                                                         │
│   Tarefa (input)                                        │
│       │                                                 │
│       ▼                                                 │
│   ┌─────────┐     ┌────────────┐     ┌──────────────┐  │
│   │PERCEPÇÃO│ ──► │ RACIOCÍNIO │ ──► │    AÇÃO      │  │
│   │         │     │            │     │              │  │
│   │O que    │     │Quais passos│     │Executar tool,│  │
│   │precisa  │     │eu preciso  │     │chamar API,   │  │
│   │ser feito│     │executar?   │     │buscar dados  │  │
│   └─────────┘     └────────────┘     └──────┬───────┘  │
│        ▲                                    │          │
│        └────────────────────────────────────┘          │
│                   (loop até ter a resposta)             │
│                                                         │
│   Resposta final (output)                               │
└─────────────────────────────────────────────────────────┘
```

---

## Componentes de um Agente de IA

| Componente | O que é | Exemplos |
|---|---|---|
| **LLM (cérebro)** | Modelo de linguagem que raciocina e decide | GPT, LLaMA, Phi-3 |
| **Task (tarefa)** | O objetivo que o agente precisa atingir | "Analise as ações da Apple" |
| **Memory (memória)** | Histórico do que já foi processado | Conversas anteriores, resultados de ferramentas |
| **Tools (ferramentas)** | O que o agente pode usar para agir no mundo | Internet, e-mail, API de SMS, banco de dados |

### Por que cada componente importa

**LLM** — é o núcleo cognitivo. Ele interpreta a tarefa, decide quais tools usar, analisa os resultados e gera a resposta. Pode ser GPT, LLaMA, Phi-3 ou qualquer outro modelo.

**Task** — define o objetivo. Um agente sem uma task clara não sabe quando parar ou o que priorizar. A task é o norte que guia todo o raciocínio.

**Memory** — sem memória, o agente "esquece" o que já fez e pode repetir chamadas ou perder contexto. A memória permite que ele use resultados anteriores para refinar a resposta.

**Tools** — é o que transforma o agente de um "conversador" em um "executor". Sem tools, o agente só pode usar o conhecimento do seu treinamento. Com tools, ele pode buscar preços em tempo real, ler e-mails, acessar documentos, enviar mensagens, etc.

```
┌─────────────────────────────────────────────┐
│              ARQUITETURA DO AGENTE           │
│                                             │
│  ┌──────────┐        ┌─────────────────┐    │
│  │  TASK    │        │    MEMORY       │    │
│  │(objetivo)│        │(histórico/cache)│    │
│  └────┬─────┘        └────────┬────────┘    │
│       │                       │             │
│       ▼                       ▼             │
│  ┌────────────────────────────────────┐     │
│  │          LLM (GPT / LLaMA / ...)   │     │
│  │     Raciocínio · Planejamento      │     │
│  └────────────────────┬───────────────┘     │
│                       │                     │
│       ┌───────────────┼───────────────┐     │
│       ▼               ▼               ▼     │
│  ┌─────────┐   ┌───────────┐   ┌──────────┐ │
│  │Internet │   │ E-mail /  │   │  APIs    │ │
│  │(busca)  │   │ WhatsApp  │   │(Yahoo,   │ │
│  └─────────┘   └───────────┘   │ SMS...)  │ │
│                                └──────────┘ │
└─────────────────────────────────────────────┘
```

---

## Multi-agentes de IA

Um único agente já é poderoso, mas sistemas com **múltiplos agentes** são ainda mais robustos. A ideia é simples: em vez de um agente generalista tentar fazer tudo, você tem **agentes especializados** que se dividem o trabalho.

### Como funciona a delegação

```
┌─────────────────────────────────────────────────────────┐
│               SISTEMA MULTI-AGENTE                      │
│                                                         │
│         Tarefa principal: "Analise as ações da Apple"   │
│                          │                              │
│                          ▼                              │
│              ┌─────────────────────┐                    │
│              │  Agente Orquestrador│                    │
│              │  (divide e delega)  │                    │
│              └──────────┬──────────┘                    │
│                         │                               │
│           ┌─────────────┴──────────────┐                │
│           ▼                            ▼                │
│  ┌─────────────────────┐   ┌────────────────────────┐   │
│  │  Agente A (GPT)     │   │  Agente B (Phi-3)      │   │
│  │                     │   │                        │   │
│  │ Tool: Yahoo Finance │   │ Tool: Busca na internet│   │
│  │ Task: Preço atual + │   │ Task: Últimas notícias │   │
│  │ histórico de ações  │   │ + análise de sentimento│   │
│  └──────────┬──────────┘   └───────────┬────────────┘   │
│             │                          │                │
│             └────────────┬─────────────┘                │
│                          ▼                              │
│               Resposta consolidada                      │
└─────────────────────────────────────────────────────────┘
```

### Benefícios do multi-agente

| Característica | Agente único | Multi-agentes |
|---|---|---|
| **Especialização** | Generalista | Cada agente é especialista em uma tarefa |
| **Modelos** | Um LLM para tudo | Cada agente pode usar um LLM diferente |
| **Escalabilidade** | Limitada | Adicione agentes conforme a necessidade |
| **Manutenção** | Prompt único e complexo | Responsabilidades bem definidas por agente |
| **Paralelismo** | Sequencial | Agentes podem operar em paralelo |

> **Por que usar modelos diferentes por agente?** Um agente que só precisa fazer buscas e resumir notícias pode usar um modelo mais leve (como Phi-3, que pode rodar localmente), enquanto o agente que faz análise financeira complexa pode usar um modelo mais poderoso (GPT-4o). Isso reduz custos sem sacrificar qualidade onde ela importa.

---

## Frameworks para Agentes de IA

Toda a estrutura de Percepção → Raciocínio → Ação poderia ser construída manualmente (com Langchain, LlamaIndex ou código puro). Porém, existem **frameworks especializados** que já fornecem todos esses componentes prontos — incluindo a integração com LLMs e tools.

### Comparativo dos frameworks abordados

| Framework | Mantido por | Licença | Pontos fortes |
|---|---|---|---|
| **CrewAI** | Empresa brasileira | Open source | Interface intuitiva para multi-agentes, amplamente adotado globalmente, ativa comunidade |
| **AutoGen** | Microsoft | Open source | Flexível, suporte nativo a conversas entre múltiplos agentes, integração com Azure |

### CrewAI

- Biblioteca **brasileira**, fundada e desenvolvida no Brasil
- Usada mundialmente — pesquisadores de Stanford, empresas globais, profissionais no LinkedIn
- Fornece os componentes de multi-agentes, tasks e tools de forma declarativa
- Foco em simplicidade na criação de "crews" (equipes de agentes)

**Fluxo simplificado do CrewAI:**

```
Input (tarefa)
     │
     ▼
 ┌────────────────────────┐
 │       CREW (equipe)    │
 │                        │
 │  Agent 1 → Task 1 ─┐  │
 │  Agent 2 → Task 2 ─┼──┼──► Tools
 │  Agent N → Task N ─┘  │
 │                        │
 │     Process Manager    │
 └────────────┬───────────┘
              │
              ▼
          Outcome (resultado final)
```

### AutoGen

- Framework da **Microsoft**, também open source
- Especializado em conversas entre múltiplos agentes
- Boa integração com o ecossistema Azure e modelos da OpenAI
- Alternativa ao CrewAI com foco em diálogos estruturados entre agentes

---

## Conceitos-chave consolidados

### LLM vs Agente de IA

```
LLM puro:
  Pergunta ──► [Modelo] ──► Resposta (baseada só no treinamento)

Agente de IA:
  Tarefa ──► [Percepção → Raciocínio → Ação] ──► Ferramentas
                    ▲                                   │
                    └───────────────────────────────────┘
                    (loop de refinamento até o objetivo)
                                 │
                                 ▼
                        Resposta contextualizada
```

### Quando usar cada abordagem

| Cenário | Abordagem recomendada |
|---|---|
| Resposta direta e simples | LLM direto (sem agente) |
| Tarefa que requer dados em tempo real | Agente com tool de busca |
| Tarefa multietapas com dependências | Agente único com memória |
| Tarefas complexas com especialização | Multi-agentes |
| Custo é fator crítico | Multi-agentes com modelos mistos |

---

## Fluxo completo do módulo

```
Problema: "LLMs respondem de forma genérica"
                    │
                    ▼
         Solução: Agentes de IA
                    │
         ┌──────────┴─────────────┐
         ▼                        ▼
  Agente único              Multi-agentes
  (1 LLM + tools)           (N LLMs especializados)
         │                        │
         └──────────┬─────────────┘
                    ▼
          Precisa de framework?
                    │
         ┌──────────┴─────────────┐
         ▼                        ▼
      CrewAI                   AutoGen
   (open source, BR)         (Microsoft)
         │                        │
         └──────────┬─────────────┘
                    ▼
         Próximas aulas: implementação prática
```

---

## Próximos passos no módulo

- Implementação prática com **CrewAI**: criação de agentes, definição de tasks e tools
- Implementação com **AutoGen**: criação de agentes com diálogos estruturados
- Casos de uso reais: análise financeira, automação de e-mails, pipelines de pesquisa
