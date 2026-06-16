# Módulo 4 — Otimizando LLMs com Fine Tuning

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- O que é Fine Tuning e como ele funciona
- Quando usar Fine Tuning (e quando **não** usar)
- A diferença entre datasets de **tarefa específica** e de **linguagem específica**
- O que são **datasets sintéticos** e seus riscos
- O custo real de fazer Fine Tuning
- Fine Tuning na OpenAI, localmente e na Cloud

---

## Revisão: os três caminhos para otimizar um LLM

Antes de entrar no Fine Tuning, é importante entender onde ele se encaixa em relação às outras abordagens:

| Abordagem | O que faz | Quando usar |
|---|---|---|
| **Prompt Engineering** | Instrui o modelo com contexto e exemplos no prompt | Maioria dos casos — sempre tente primeiro |
| **RAG** | Fornece documentos relevantes dinamicamente ao modelo | Quando a resposta depende de dados específicos/atualizados |
| **Fine Tuning** | Re-treina o modelo com dados próprios | Quando as anteriores não resolvem — tarefas muito específicas ou linguagem especializada |

> **Regra de ouro da aula:** na maioria dos casos, LLMs **não precisam** de Fine Tuning. Um bom prompt ou uma boa arquitetura RAG resolve a maior parte dos problemas. Fine Tuning é caro, trabalhoso e deve ser a última opção.

---

## O que é Fine Tuning?

Fine Tuning é o processo de **re-treinar um modelo já pré-treinado** usando um dataset próprio e específico, adaptando o comportamento do modelo para um contexto ou tarefa determinada.

```
Modelo pré-treinado (GPT, LLaMA, Gemini...)
          +
  Dataset próprio (pares pergunta-resposta)
          │
          ▼
   Processo de treinamento
          │
          ▼
  Novo modelo especializado
          │
          ▼
  Usuário interage com o modelo especializado
```

O modelo resultante não é mais o modelo genérico original — é uma versão especializada, com os pesos ajustados para o domínio que você treinou.

---

## Por que usar Fine Tuning?

### Caso 1 — Tarefa muito específica

Quando você quer que o modelo execute **sempre** uma tarefa muito delimitada, sem desviar para outros assuntos.

**Exemplo:** classificador de notícias por categoria.

```
Entrada: "Banco Central anuncia novo aumento da taxa Selic"
Saída esperada: "Economia"

Entrada: "Seleção brasileira vence a Copa do Mundo"
Saída esperada: "Esportes"
```

Com prompt, o modelo pode às vezes sair da tarefa e responder perguntas aleatórias. Com Fine Tuning, você garante que ele **só** classifica — nada mais.

### Caso 2 — Linguagem muito específica

Quando o modelo precisa dominar um vocabulário ou estilo de comunicação que está **muito além do que está no treinamento geral**.

**Exemplos:**
- Terminologia médica altamente técnica
- Linguagem jurídica específica de um país
- Jargão interno de uma empresa ou setor

O modelo genérico sabe um pouco de medicina, mas não domina a terminologia de uma especialidade específica com a precisão necessária para uso clínico. Para isso, o Fine Tuning com um dataset de milhões de perguntas e respostas médicas especializadas transforma o modelo num especialista de domínio.

---

## Tipos de datasets

### Dataset para tarefa específica

- **Tamanho:** relativamente pequeno
- **Estrutura:** pares de entrada-saída (texto → categoria, pergunta → resposta restrita)
- **Custo:** mais barato e rápido de criar e de treinar
- **Exemplo:** algumas centenas ou milhares de exemplos de classificação

### Dataset para linguagem específica

- **Tamanho:** muito grande — o exemplo da aula cita **20 milhões de linhas** de perguntas e respostas médicas
- **Estrutura:** pares de pergunta-resposta no domínio especializado
- **Custo:** alto — tanto para criar o dataset quanto para treinar o modelo
- **Tempo:** significativamente mais longo

---

## Datasets sintéticos — oportunidade e risco

Uma tendência é usar um LLM genérico (como o próprio GPT ou Gemini) para **gerar automaticamente** o dataset que será usado no Fine Tuning. Isso é chamado de **dataset sintético**.

**A lógica:**
```
GPT (modelo genérico) gera pares pergunta-resposta
        ↓
Dataset gerado automaticamente
        ↓
Fine Tuning com esse dataset
        ↓
Modelo especializado
```

**O problema:** se o modelo genérico não é preciso na tarefa ou linguagem que você quer especializar, ele vai **propagar erros** para o dataset — e o modelo treinado aprenderá esses erros como se fossem corretos.

> "Se o modelo genérico não é muito bom para performar essa tarefa específica, o que garante que ele vai acertar na criação do dataset?"

**Recomendação:** se usar datasets sintéticos, **sempre valide com revisão humana** antes de treinar. Não pule essa etapa.

---

## Custo do Fine Tuning

Fine Tuning é caro. Os custos envolvem:

1. **Criação do dataset** — tempo de especialistas para rotular e validar os dados
2. **Computação de treinamento** — processamento de GPU para re-treinar o modelo (cobrado por token no caso da OpenAI, ou por hora de GPU na cloud)
3. **Inferência** — modelos fine-tuned costumam ser mais caros para chamar do que os modelos base

**Abordagens do curso:**
- Fine Tuning via API da **OpenAI** (pago por token de treinamento)
- Fine Tuning **local** (requer hardware ou emulação)
- Fine Tuning na **Cloud** (AWS, GCP, Azure — com créditos/cupons quando possível)

---

## Quando Fine Tuning é realmente necessário?

Esgote as alternativas antes de decidir:

```
1. Meu prompt está bem escrito?
   └─ Não → Melhore o prompt primeiro

2. Preciso de dados específicos/atualizados?
   └─ Sim → Tente RAG

3. O RAG ainda não é suficiente?
   └─ A tarefa é muito restrita ou preciso de linguagem especializada?
        └─ Sim → Considere Fine Tuning

4. Tenho dataset de qualidade?
   └─ Não → Construa e valide o dataset antes de tudo
```

### Sinais de que Fine Tuning pode ser necessário

| Situação | Justificativa |
|---|---|
| O modelo ignora as instruções do prompt com frequência | Fine Tuning "ensina" o comportamento de forma mais profunda |
| Você precisa de um vocabulário/tom muito específico que prompts não capturam | Linguagem especializada exige treinamento, não instrução |
| A tarefa é sempre a mesma e muito restrita (classificação, extração) | Fine Tuning garante consistência que prompt não garante |
| Você quer que o modelo **nunca** responda fora do escopo | Comportamento de recusa precisa ser treinado |

### Sinais de que Fine Tuning **não** é necessário

| Situação | Alternativa |
|---|---|
| O modelo "quase" acerta com um bom prompt | Refine o prompt — é mais barato |
| Você precisa de informações atualizadas ou privadas | Use RAG |
| O caso de uso é exploratório ou ainda indefinido | Não invista em Fine Tuning ainda |
| Você não tem dataset de qualidade | Construir dataset ruim piora o modelo |

---

## Resumo

```
LLM genérico
    │
    ├──► Prompt Engineering ──► Resolve a maioria dos casos (barato, rápido)
    │
    ├──► RAG ──────────────────► Resolve dados específicos/atualizados (médio custo)
    │
    └──► Fine Tuning ───────────► Especializa o modelo (caro, trabalhoso)
              │
              ├── Tarefa específica ──► Dataset pequeno, custo menor
              └── Linguagem específica ──► Dataset enorme, custo alto
```

> O instrutor deixa um spoiler importante: nas próximas aulas do curso, essa frase ("na maioria dos casos, LLMs não precisam de Fine Tuning") será revisitada e ajustada — pois existem **outros tipos de modelos** (além dos LLMs) para os quais o Fine Tuning faz mais sentido e é mais acessível.

---

## Próximas aulas do módulo

- Fine Tuning na plataforma da **OpenAI** (via interface e API)
- Fine Tuning **localmente** (sem depender de APIs externas)
- Fine Tuning na **Cloud** (AWS/GCP com créditos)
