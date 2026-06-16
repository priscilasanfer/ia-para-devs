# AutoGen Studio — Multi-Agentes Low-Code da Microsoft

## O que é este módulo

Introdução ao **AutoGen Studio**, a interface low-code do framework de agentes da Microsoft. Em vez de escrever código para criar agentes, o AutoGen Studio oferece uma interface web onde você configura modelos, cria agentes, define skills (ferramentas) e monta workflows — e ao final exporta tudo como código Python pronto para produção.

O projeto deste módulo constrói uma **agência de geração de imagens**: um diretor de arte transforma pedidos vagos em prompts ricos e detalhados, e um executor usa esses prompts para gerar imagens via DALL-E.

---

## AutoGen Studio vs CrewAI

| Característica | CrewAI | AutoGen Studio |
|---|---|---|
| **Abordagem** | Code-first (Python) | Low-code (interface web) + exportação |
| **Mantido por** | Empresa brasileira | Microsoft |
| **Licença** | Open source | Open source |
| **Interface visual** | Não | Sim (AutoGen Studio) |
| **Exportação** | N/A | JSON exportável → código Python |
| **Execução de código** | Via tools/Langchain | User Proxy Agent executa localmente |
| **Hierarquia** | Process.sequential / hierarchical | Sequential / Autonomous workflow |
| **Versão estável** | — | 0.2 (0.4 em preview no momento do curso) |

---

## Instalação e inicialização

```bash
# Instalar o AutoGen Studio
pip install autogenstudio

# Iniciar a interface web na porta 8082
autogenstudio ui --port 8082
```

Após executar, acesse: `http://localhost:8082`

> O AutoGen Studio abre direto no **Playground**. A área de construção fica na aba **Build**.

---

## Estrutura da interface (aba Build)

```
BUILD
├── Models   → Configuração dos LLMs (GPT-4, etc.)
├── Skills   → Funções Python que os agentes podem executar
├── Agents   → Criação e configuração dos agentes
└── Workflows → Orquestração dos agentes em fluxos de trabalho
```

---

## Passo a passo: agência de geração de imagens

### Fluxo da solução

```
Usuário digita pedido vago
(ex: "paint me a picture centered around New York")
              │
              ▼
┌─────────────────────────┐
│   User Proxy Agent      │
│  (entrada da conversa   │
│   + executa código)     │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Group Chat Manager     │
│  (orquestra os agentes) │
└────────────┬────────────┘
             │
      ┌──────┴──────┐
      ▼             ▼
┌──────────┐  ┌─────────────────┐
│   Art    │  │  Art Executor   │
│ Director │  │   Assistant     │
│ Planner  │  │                 │
│          │  │ Recebe prompts  │
│ Transforma│  │ e gera o código│
│ pedido   │  │ Python para     │
│ em 5     │  │ chamar DALL-E   │
│ prompts  │  └────────┬────────┘
│ detalhados│          │
└──────────┘           │
                       ▼
            User Proxy executa o código
                       │
                       ▼
              Imagens geradas e salvas
```

---

### Etapa 1 — Configurar o modelo (Models)

Na aba **Build → Models**, adicione e configure o GPT-4:

| Campo | Valor |
|---|---|
| Model name | `gpt-4-1106-preview` (ou o disponível) |
| API Key | Sua chave da OpenAI |

Clique em **Test Model** para validar a conexão antes de salvar.

> O AutoGen sempre tentará usar o modelo configurado. Se nenhum modelo for associado a um agente, ele usa o padrão configurado globalmente.

---

### Etapa 2 — Criar o Workflow

Na aba **Build → Workflows**, crie um novo workflow:

| Campo | Valor |
|---|---|
| Nome | `Painter` |
| Tipo | `Autonomous` (Group Chat) |
| Descrição | `Group chat workflow images` |
| LLM | GPT-4 |
| Summary Method | `last` ou `llm` (ver tabela abaixo) |

**Tipos de workflow:**

| Tipo | Como funciona | Quando usar |
|---|---|---|
| **Sequential** | Agentes executam em ordem fixa, um após o outro | Pipeline com etapas definidas e previsíveis |
| **Autonomous** | Um manager LLM orquestra dinamicamente qual agente age a seguir | Tarefas complexas onde a ordem pode variar |

**Summary Method:**

| Opção | Comportamento |
|---|---|
| `last` | Usa a última mensagem da conversa como resumo final |
| `llm` | Usa o próprio LLM para sumarizar toda a conversa e gerar o output final |

O workflow tem sempre dois papéis fixos:
- **Sender:** `User Proxy Agent` (quem inicia a conversa)
- **Receiver:** o agente ou grupo que recebe e processa

---

### Etapa 3 — Criar o User Proxy Agent

O **User Proxy Agent** já existe como padrão no AutoGen Studio. Ele tem dois papéis simultâneos:

1. **Representa o usuário** — é por onde entra o input da conversa
2. **Executa código** — como os LLMs não executam código diretamente, o User Proxy age como um terminal, executando os blocos Python/Shell que os agentes assistentes produzem

**Configurações importantes:**

| Parâmetro | Valor usado | Descrição |
|---|---|---|
| `Human Input Mode` | `NEVER` | Não interrompe para pedir input humano durante a execução |
| `Code Execution` | `local` | Executa o código gerado localmente na máquina |
| `Models` | GPT-4 configurado | Modelo associado |
| `Skills` | Nenhuma | Este agente não precisa de skills |

> **Por que o User Proxy executa código?**
> No AutoGen, os agentes *assistentes* apenas sugerem código em blocos Python/Shell. Quem de fato executa esses blocos é o User Proxy Agent, que funciona como se fosse o usuário rodando o script no terminal. Isso mantém os LLMs no papel de "planejadores" e o User Proxy no papel de "executor".

---

### Etapa 4 — Criar o Group Chat Manager

Na aba **Build → Agents**, crie um novo agente do tipo **Group Chat**:

| Parâmetro | Valor | Descrição |
|---|---|---|
| Nome | `Group Chat Manager` | |
| Tipo | `GroupChat` | |
| `Max Consecutive Auto Reply` | `10` | Máximo de respostas automáticas antes de encerrar |
| `Human Input Mode` | `NEVER` | Sem interrupção para input humano |
| `Allow Repeat Speaker` | `True` | Permite que o manager direcione para o mesmo agente duas vezes seguidas |
| `Speaker Selection` | `auto` | O LLM decide quem fala a seguir |
| `Models` | GPT-4 | |
| `Skills` | Nenhuma | Não executa código diretamente |

**Opções de Speaker Selection:**

| Opção | Comportamento |
|---|---|
| `auto` | O LLM do manager escolhe o próximo agente com base no contexto |
| `random` | Escolha aleatória entre os agentes disponíveis |
| `round_robin` | Rotaciona entre os agentes em ordem |

---

### Etapa 5 — Criar o Art Director Planner

Na aba **Build → Agents**, crie um novo **Assistant Agent**:

| Parâmetro | Valor |
|---|---|
| Nome | `Art Director Planner` |
| Tipo | `AssistantAgent` |
| `Max Consecutive Auto Reply` | `8` |
| `Human Input Mode` | `NEVER` |
| `Models` | GPT-4 |
| `Skills` | Nenhuma |

**System Message:**

```
You are a helpful assistant that can act like a talented art director for a commission painting piece.

You can take users high level requests and formulate brilliant, diverse artistic directions from there, with intricate details. Describe the look, feel and style for each.

If the user does not specify the number of pieces they want, create a default of 5 pieces.

The styles may be: Modern, Minimalist, 3D Cartoon, Dark, 1990's Movies, etc.

Just be creative and detailed.

The ideas you create will be implemented by the Art Executor Assistant.
```

> **Por que o system message é tão importante aqui?**
> No AutoGen Studio, o system message é o equivalente ao `role` + `goal` + `backstory` do CrewAI — ele define completamente a personalidade, capacidade e restrições do agente. Um system message bem elaborado é o principal fator que determina a qualidade do output.

---

### Etapa 6 — Criar a Skill de geração de imagens

Na aba **Build → Skills**, crie uma nova skill:

| Campo | Valor |
|---|---|
| Nome | `generate_and_save_images` |
| Linguagem | Python |

**Código da skill:**

```python
# Skill: generate_and_save_images
# Gera imagens usando DALL-E (OpenAI) e salva localmente

import os
from openai import OpenAI

OPENAI_API_KEY = "sk-..."  # substitua pela sua chave

def generate_and_save_images(query: str, image_size: str = "1024x1024") -> list[str]:
    """
    Gera imagens usando DALL-E com base em um prompt e as salva localmente.

    Args:
        query: Descrição detalhada da imagem a ser gerada
        image_size: Tamanho da imagem (ex: "1024x1024", "512x512")

    Returns:
        Lista com os caminhos dos arquivos de imagem salvos
    """
    client = OpenAI(api_key=OPENAI_API_KEY)
    saved_files = []

    response = client.images.generate(
        model="dall-e-3",
        prompt=query,
        n=1,
        size=image_size
    )

    # Baixa e salva cada imagem gerada
    for i, image_data in enumerate(response.data):
        import requests
        from datetime import datetime

        image_url = image_data.url
        img_response = requests.get(image_url)

        if img_response.status_code == 200:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"generated_image_{timestamp}_{i}.png"
            with open(filename, "wb") as f:
                f.write(img_response.content)
            saved_files.append(filename)

    return saved_files
```

> Esta skill usa o modelo `dall-e-3` da OpenAI para gerar imagens a partir de prompts de texto e salva os arquivos `.png` localmente.

---

### Etapa 7 — Criar o Art Executor Assistant

Na aba **Build → Agents**, crie um novo **Assistant Agent**:

| Parâmetro | Valor |
|---|---|
| Nome | `Art Executor Assistant` |
| Tipo | `AssistantAgent` |
| `Max Consecutive Auto Reply` | `8` |
| `Human Input Mode` | `NEVER` |
| `Models` | GPT-4 |
| `Skills` | `generate_and_save_images` |

**System Message:**

```
You are a helpful AI assistant that can take artistic directions and ideas and figure out how to address or implement them.

If you are given multiple ideas, create an array of these ideas and efficiently call the right functions in batch.

Solve tasks by using code and language skills. Suggest Python code in a Python block, or shell script in a shell block for the user to execute.
```

> **A divisão de responsabilidades entre os agentes:**
> - O **Art Director Planner** *pensa* e cria os prompts criativos
> - O **Art Executor Assistant** *planeja o código* para executar esses prompts
> - O **User Proxy** *roda o código* de fato na máquina local
>
> Essa separação reflete o princípio do AutoGen: cada agente tem uma única função bem definida.

---

### Etapa 8 — Conectar os agentes ao workflow

Volte em **Build → Workflows → Painter**:

1. Configure o **Receiver** como `Group Chat Manager`
2. No **Group Chat Manager**, adicione os agentes ao grupo:
   - `Art Director Planner`
   - `Art Executor Assistant`

O User Proxy já está como Sender por padrão.

---

### Etapa 9 — Executar no Playground

1. Vá para **Playground → New Session**
2. Selecione o workflow `Painter`
3. Digite um pedido, ex:

```
Paint me a picture centered around New York
```

**O que acontece por baixo (visível no terminal):**

```
User Proxy  →  Group Chat Manager  (input do usuário)
                      │
                      ▼ (speaker selection: auto)
            Art Director Planner   (gera 5 prompts detalhados)
                      │
                      ▼
            Art Executor Assistant  (monta array de prompts
                                     e gera código Python)
                      │
                      ▼
            User Proxy              (execute code block,
                                     language: python)
                      │
                      ▼
              Imagens salvas localmente (.png)
```

> **Sobre erros de execução:** é normal que o User Proxy encontre erros ao executar o código na primeira tentativa (ex: dependência faltando, path inválido). O AutoGen lida com isso automaticamente — o executor analisa o erro e tenta uma solução alternativa antes de desistir.

---

## Exportando o workflow como código Python

Uma das maiores vantagens do AutoGen Studio é poder construir o workflow visualmente e depois exportar como código Python para usar em produção, sem a interface web.

1. Vá em **Build → Workflows**
2. Clique no botão **Export**
3. Baixe o arquivo JSON

**Para executar o workflow exportado:**

```python
from autogenstudio import WorkflowManager

# Carrega o workflow exportado
workflow_manager = WorkflowManager(workflow="painter_workflow.json")

# Executa com um input
task = "Paint me a picture centered around New York"
workflow_manager.run(message=task)
```

> Isso executa todo o multi-agente diretamente no Python, sem necessidade da interface web. O fluxo low-code → exportação → código é ideal para prototipagem rápida: você experimenta na interface, valida o comportamento e aí integra em uma aplicação real.

---

## Conceitos-chave do AutoGen Studio

### Tipos de agentes disponíveis

| Tipo | Função | Quando usar |
|---|---|---|
| `UserProxyAgent` | Representa o usuário; executa código localmente | Sempre presente — é o ponto de entrada |
| `AssistantAgent` | Agente assistente que planeja e sugere ações | Para tarefas específicas (planejar, escrever, analisar) |
| `GroupChatManager` | Orquestra múltiplos agentes em um grupo | Para coordenar 3+ agentes |

### Human Input Mode

| Modo | Comportamento |
|---|---|
| `ALWAYS` | Pausa e pede confirmação humana a cada resposta do agente |
| `TERMINATE` | Pede input humano apenas quando o agente não tem mais nada para responder |
| `NEVER` | Totalmente autônomo, sem interrupção humana |

### Skills vs Tools (comparativo CrewAI)

| Conceito | AutoGen Studio | CrewAI |
|---|---|---|
| **Nome** | Skills | Tools |
| **Definição** | Função Python cadastrada na interface | Função decorada com `@tool` ou `Tool()` |
| **Atribuição** | Associada ao agente via interface | `Agent(tools=[...])` ou `Task(tools=[...])` |
| **Executor** | User Proxy Agent | O próprio agente (via Langchain) |

---

## Fluxo completo do módulo

```
Interface AutoGen Studio (localhost:8082)
              │
    ┌─────────┼──────────┐
    ▼         ▼          ▼
 Models     Skills     Agents
(GPT-4)   (DALL-E fn)  (4 agentes)
    │         │          │
    └─────────┼──────────┘
              ▼
           Workflow
         (Autonomous)
              │
        Playground
    (teste interativo)
              │
           Export
        (JSON → Python)
              │
    WorkflowManager.run()
    (uso em produção sem UI)
```
