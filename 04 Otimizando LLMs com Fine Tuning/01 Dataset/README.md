# Módulo 4 — Fine Tuning: Preparação do Dataset

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- Como estruturar um dataset para Fine Tuning
- Como carregar datasets do Hugging Face com a biblioteca `datasets`
- Como limpar e manipular dados com `.map()`
- Como separar os dados em treino e teste (train/test split)
- Como converter o dataset para o formato **JSONL** esperado pela OpenAI
- O custo real do Fine Tuning na plataforma da OpenAI

---

## O caso de uso: classificador de hate speech

O projeto deste módulo é treinar um modelo para **classificar comentários de redes sociais** como "hate speech" (discurso de ódio) ou "no hate speech". O Fine Tuning garante que o modelo:

- Sempre responda **apenas** com a classificação — sem sair do escopo
- Seja mais consistente do que um prompt genérico
- Reconheça nuances de linguagem em **português brasileiro**

---

## O dataset: `hate_speech_portuguese`

Fonte: [Hugging Face — hate_speech_portuguese](https://huggingface.co/datasets/hate_speech_portuguese)

- **5.670 tweets** em português
- **Anotação binária:** `0` = sem hate speech, `1` = com hate speech
- Anotado manualmente por humanos

> **Por que esse dataset?** Ele está em português e tem uma estrutura simples (texto + label), ideal para demonstrar o processo de Fine Tuning de classificação.

---

## Formato do dataset para Fine Tuning

### Formato Prompt-Completion (DA2 / legado)

Formato mais simples, compatível com vários modelos:

```json
{"prompt": "texto do comentário", "completion": "hate speech"}
{"prompt": "outro comentário", "completion": "no hate speech"}
```

### Formato Messages (GPT-3.5-turbo / GPT-4)

Formato com roles, que a OpenAI usa nos modelos mais recentes:

```jsonl
{"messages": [
  {"role": "system", "content": "Seu trabalho é classificar os comentários do usuário em hate speech e no hate speech"},
  {"role": "user",   "content": "texto do comentário aqui"},
  {"role": "assistant", "content": "hate speech"}
]}
{"messages": [
  {"role": "system", "content": "Seu trabalho é classificar os comentários do usuário em hate speech e no hate speech"},
  {"role": "user",   "content": "outro comentário"},
  {"role": "assistant", "content": "no hate speech"}
]}
```

**Neste módulo foi usado o formato Messages**, que é o padrão para os modelos atuais e também é compatível com outros LLMs, eliminando a necessidade de criar datasets diferentes para cada plataforma.

---

## Instalação

```bash
pip install datasets
```

---

## Passo a passo da preparação

### 1. Importar o dataset do Hugging Face

```python
import json
from datasets import load_dataset

dataset = load_dataset("hate_speech_portuguese", split="train")
print(dataset)
# Dataset({features: ['text', 'label', ...], num_rows: 5670})
```

**Como funciona `load_dataset`?**

A biblioteca `datasets` do Hugging Face baixa automaticamente o dataset pelo identificador (o caminho na URL do HuggingFace). Não é preciso baixar o arquivo manualmente.

---

### 2. Remover colunas desnecessárias

```python
# Manter apenas 'text' (o comentário) e 'label' (0 ou 1)
dataset = dataset.remove_columns(["coluna1", "coluna2", "coluna3", ...])
print(dataset)
# Dataset({features: ['text', 'label'], num_rows: 5670})
```

---

### 3. Reduzir o tamanho para economizar custo

```python
# Pegar apenas 10% do dataset (567 linhas em vez de 5.670)
dataset = load_dataset(
    "hate_speech_portuguese",
    split="train[:10%]"
)
print(len(dataset))  # 567
```

> **Aviso importante:** usar apenas 10% reduz o custo de treinamento, mas também reduz a qualidade do Fine Tuning. Para uso em produção, use o dataset completo.

---

### 4. Train/Test Split (80% treino, 20% teste)

```python
dataset = dataset.train_test_split(test_size=0.2)

# dataset["train"]  → 453 linhas (80%)
# dataset["test"]   → 114 linhas (20%)

print(dataset["train"])   # 453 exemplos
print(dataset["test"])    # 114 exemplos
```

**Por que separar em treino e teste?**

O conjunto de **teste** (também chamado de validação) é o que o modelo **nunca viu durante o treinamento**. Ele é usado para medir se o modelo realmente aprendeu a tarefa ou apenas memorizou os dados de treino.

Na plataforma da OpenAI, você pode subir o arquivo de validação separadamente para acompanhar as **métricas de treinamento** em tempo real.

---

### 5. Limpar os dados com `.map()`

O método `.map()` aplica uma função a **cada linha** do dataset automaticamente — tanto no split de treino quanto no de teste.

#### Remover `\n` (quebras de linha)

Alguns tweets têm `\n` no meio do texto (um enter capturado como string). Isso pode interferir na qualidade do embedding e do treinamento:

```python
def remove_newline(example):
    example["text"] = example["text"].replace("\n", " ")
    return example

dataset = dataset.map(remove_newline)
```

> **Cuidado:** `.map()` **não modifica** o dataset original — você precisa salvar o resultado de volta na variável.

#### Converter labels numéricos em texto

O label original é `0` ou `1` (inteiro). O modelo de chat precisa gerar **texto**, não números. A solução é criar uma nova coluna `label_text`:

```python
def label_to_text(example):
    # Cria nova coluna (não substitui a original — tipos incompatíveis)
    example["label_text"] = "no hate speech" if example["label"] == 0 else "hate speech"
    return example

dataset = dataset.map(label_to_text)

# Remover a coluna numérica original
dataset = dataset.remove_columns(["label"])
```

**Por que não substituir diretamente `example["label"]`?**

A coluna `label` é do tipo `int` no schema do dataset. Tentar atribuir uma string a ela gera um erro de tipo. A solução é criar uma coluna nova (`label_text`) do tipo string e remover a original.

---

### 6. Converter para JSONL e salvar

O formato **JSONL** (JSON Lines) é o que a OpenAI exige para o Fine Tuning. Cada linha do arquivo é um objeto JSON independente — uma linha por exemplo de treino.

```python
def dataset_to_jsonl(dataset, file_name: str):
    with open(file_name, "w", encoding="utf-8") as f:
        for example in dataset:
            json_object = {
                "messages": [
                    {
                        "role": "system",
                        "content": "Seu trabalho é classificar os comentários do usuário em hate speech e no hate speech"
                    },
                    {
                        "role": "user",
                        "content": example["text"]
                    },
                    {
                        "role": "assistant",
                        "content": example["label_text"]
                    }
                ]
            }
            f.write(json.dumps(json_object, ensure_ascii=False) + "\n")

# Gerar arquivo de treino
dataset_to_jsonl(dataset["train"], "train.jsonl")      # 453 linhas

# Gerar arquivo de validação
dataset_to_jsonl(dataset["test"], "validation.jsonl")  # 114 linhas
```

**Parâmetros explicados:**

| Parâmetro | Função |
|---|---|
| `open(..., "w")` | Abre o arquivo para escrita (cria se não existir, sobrescreve se existir) |
| `encoding="utf-8"` | Garante que acentos e caracteres especiais do português sejam gravados corretamente |
| `json.dumps(..., ensure_ascii=False)` | Serializa o objeto JSON sem escapar caracteres especiais (ã, é, ç, etc.) |
| `+ "\n"` | Adiciona quebra de linha para separar os objetos JSON (formato JSONL) |

**Resultado esperado (`train.jsonl`):**

```jsonl
{"messages": [{"role": "system", "content": "Seu trabalho é classificar..."}, {"role": "user", "content": "Afronta os portugueses e não para"}, {"role": "assistant", "content": "hate speech"}]}
{"messages": [{"role": "system", "content": "Seu trabalho é classificar..."}, {"role": "user", "content": "Excelente artigo, parabéns!"}, {"role": "assistant", "content": "no hate speech"}]}
```

---

## Fluxo completo da preparação

```
Dataset original (HuggingFace)
    5.670 tweets | colunas: text, label, e outras
            │
            ▼ remove_columns()
    2 colunas: text, label
            │
            ▼ split="train[:10%]"
    567 linhas (10% para reduzir custo)
            │
            ▼ train_test_split(test_size=0.2)
    ┌────────────────────┐
    │  train: 453 linhas │
    │  test:  114 linhas │
    └────────────────────┘
            │
            ▼ .map(remove_newline)
    \n removidos de todos os textos
            │
            ▼ .map(label_to_text)
    label_text: "hate speech" ou "no hate speech"
            │
            ▼ remove_columns(["label"])
    colunas finais: text, label_text
            │
            ▼ dataset_to_jsonl()
    ┌───────────────────────────┐
    │  train.jsonl (453 linhas) │
    │  validation.jsonl (114)   │
    └───────────────────────────┘
            │
            ▼ Upload para OpenAI
    Fine Tuning job
```

---

## Subindo o dataset na OpenAI

Acesse [platform.openai.com](https://platform.openai.com) → **Fine-tuning** → **Create**:

1. **Training data:** faça upload do `train.jsonl`
2. **Validation data** (opcional mas recomendado): faça upload do `validation.jsonl`
3. **Base model:** selecione o modelo base (ex: `gpt-3.5-turbo`)
4. Confirme e inicie o job de Fine Tuning

Também é possível iniciar o Fine Tuning via código Python (será abordado nas próximas aulas).

---

## Custo do Fine Tuning na OpenAI

| Operação | Modelo | Preço |
|---|---|---|
| **Uso normal (input)** | GPT-4o Mini | $0,15 / 1M tokens |
| **Uso normal (output)** | GPT-4o Mini | $0,60 / 1M tokens |
| **Fine Tuning (treinamento)** | GPT-4o Mini | $3,00 / 1M tokens |
| **Fine Tuning (input)** | GPT-4o Mini | $0,30 / 1M tokens |
| **Fine Tuning (output)** | GPT-4o Mini | $1,20 / 1M tokens |

**Observações:**
- O treinamento é cobrado uma vez (por número de tokens processados no dataset × número de épocas)
- Após o treinamento, **usar** o modelo fine-tuned custa o dobro do modelo base
- Um dataset de 453 exemplos com tokens médios de ~50 tokens = ~22.650 tokens → custo de treinamento irrisório, mas datasets maiores custam proporcionalmente mais

> **Resumo de custo:** Fine Tuning custa no mínimo o dobro do uso normal do modelo, somado ao custo de treinamento. Certifique-se de que o ganho em qualidade justifica esse custo antes de investir.

---

## Próximas aulas do módulo

- Submeter o job de Fine Tuning via API da OpenAI (código Python)
- Avaliar as métricas do treinamento
- Fine Tuning na AWS (com créditos)
- Fine Tuning com LLaMA localmente (sem custo de API)
