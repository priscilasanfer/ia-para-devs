# Alternativas aos LLMs

Aula 01  
├── SLMs  
├── Fine-Tuning mais barato  
└── Phi-3  

Aula 02  
├── Nem toda tarefa precisa gerar texto  
├── BERT  
└── Transformers  

Aula 03  
├── Google Colab  
├── GPU gratuita  
└── Hugging Face  

Aula 04  
├── transformers  
├── datasets  
├── evaluate  
├── Upload dos arquivos  
└── load_dataset()  

Aula 05  
├── bert-base-uncased  
├── AutoTokenizer  
├── map()  
├── transform_labels()  
└── DataCollatorWithPadding  

Aula 06  
├── AutoModelForSequenceClassification  
├── TrainingArguments  
├── Trainer  
├── train()  
├── evaluate()  
└── Accuracy ≈ 75%  

## Aula 01 - SLMs e outros modelos

## Objetivo

Entender por que, em muitos casos, fazer Fine-Tuning em um Large Language Model (LLM) pode não ser a melhor opção, e conhecer os Small Language Models (SLMs) como alternativa.

---

# Nem sempre é necessário fazer Fine-Tuning

Uma das principais ideias do curso é:

> Na maioria dos casos, LLMs não precisam de Fine-Tuning.

Muitos problemas podem ser resolvidos utilizando:

* Prompt Engineering
* RAG (Retrieval Augmented Generation)
* Contexto adicional
* Boas instruções

Sem a necessidade de treinar um modelo.

---

# Quando o Fine-Tuning faz sentido?

Quando é necessário especializar um modelo para uma tarefa específica.

Exemplos:

* Classificação de texto
* Hate Speech Detection
* Análise de sentimentos
* Categorizações
* Tarefas muito específicas do negócio

---

# LLMs

Large Language Models são modelos muito grandes.

Exemplos:

* GPT-4
* Llama 3

Características:

* Grande quantidade de parâmetros.
* Alto custo computacional.
* Necessitam de GPUs robustas.
* Mais caros para Fine-Tuning.

---

## GPT-4

Estimativa:

```text id="63dso8"
500 bilhões a 1 trilhão de parâmetros
```

---

## Llama 3

Modelo open-source da Meta.

Versão maior:

```text id="4ep8y0"
405 bilhões de parâmetros
```

Apesar de ser open source, é inviável executá-lo diretamente em um computador comum.

Normalmente é necessário:

* GPU dedicada.
* Servidores mais robustos.
* Máquinas virtuais.

---

# SLMs

SLM significa:

```text id="k9v4hq"
Small Language Model
```

São modelos menores e mais leves.

Objetivos:

* Reduzir custo.
* Facilitar Fine-Tuning.
* Possibilitar execução local.
* Especialização para tarefas específicas.

---

# Exemplo: Phi-3

Modelo da Microsoft.

Quantidade aproximada:

```text id="zsm7l2"
3 bilhões de parâmetros
```

Comparado com:

| Modelo  | Nº de parâmetros         |
| ------- | ------------------------ |
| Phi-3   | ~3 bilhões               |
| Llama 3 | ~405 bilhões             |
| GPT-4   | ~500 bilhões a 1 trilhão |

---

# Vantagens dos SLMs

## Menor custo

Fine-Tuning mais barato.

---

## Execução local

Em alguns casos, é possível rodar o modelo na própria máquina.

---

## Especialização

São projetados justamente para serem ajustados para tarefas específicas.

---

## Menor necessidade de infraestrutura

Podem ser utilizados com recursos computacionais mais modestos.

---

# Comparação

## LLMs

Ideal para:

* Uso geral.
* Chatbots.
* Assistentes.
* RAG.
* Prompt Engineering.

Normalmente:

```text id="zhn8hp"
Não precisam de Fine-Tuning.
```

---

## SLMs

Ideal para:

* Classificação.
* Tarefas específicas.
* Casos especializados.
* Fine-Tuning de baixo custo.

Normalmente:

```text id="g0j30o"
Precisam de Fine-Tuning.
```

---

# Estratégia recomendada

```text id="6m9i6w"
Problema
    ↓
Prompt Engineering
    ↓
RAG
    ↓
LLM sem Fine-Tuning
    ↓
(se ainda não resolver)
    ↓
SLM + Fine-Tuning
```

---

# Fine-Tuning em SLMs

O processo é praticamente o mesmo visto anteriormente:

### AWS

* Escolha do modelo.
* Dataset.
* Fine-Tuning.
* Deploy.

### Azure

* Escolha do modelo.
* Dataset.
* Fine-Tuning.
* Deploy.

Exemplo:

```text id="3f7ws5"
Microsoft Phi-3
```

---

# Pontos importantes

* LLMs foram criados para funcionar bem sem Fine-Tuning.
* Fine-Tuning de LLMs é caro.
* Prompt Engineering e RAG resolvem muitos problemas.
* SLMs são uma alternativa mais econômica.
* O Phi-3 da Microsoft possui cerca de 3 bilhões de parâmetros.
* SLMs são mais adequados para Fine-Tuning.
* Em alguns cenários é possível executar SLMs localmente.


# Alternativas aos LLMs

## Aula 02 - Quando nem LLM nem SLM são necessários

## Objetivo

Entender que nem todo problema exige um modelo capaz de gerar texto.

Em muitos casos, um modelo de linguagem especializado é suficiente e mais eficiente.

---

# O problema utilizado no curso

Entrada:

```text id="0d69u4"
Comentário em uma rede social
```

Saída esperada:

```text id="4x0r7o"
Hate Speech
```

ou

```text id="wbljol"
No Hate Speech
```

---

# O que estamos realmente fazendo?

Não estamos pedindo para o modelo:

* Escrever um texto.
* Criar um e-mail.
* Resumir um artigo.
* Gerar código.

Estamos apenas classificando uma entrada em duas categorias.

---

# Capacidades dos LLMs

Modelos como GPT e Llama são excelentes para:

* Gerar texto.
* Criar código.
* Resumir documentos.
* Responder perguntas.
* Produzir conteúdo.

Porém, em tarefas simples de classificação, grande parte dessas capacidades é desnecessária.

---

# O problema do excesso

Utilizar um LLM para responder apenas:

```text id="g9kt4x"
Hate Speech
```

ou

```text id="nzyu3v"
No Hate Speech
```

é utilizar uma ferramenta muito mais poderosa (e cara) do que o necessário.

---

# Nem sempre precisamos de:

## LLM

Large Language Model.

Exemplos:

* GPT
* Llama

---

## SLM

Small Language Model.

Exemplos:

* Phi-3
* Gemma

---

# O que realmente precisamos?

Um modelo de linguagem capaz de:

1. Interpretar o texto.
2. Compreender o contexto.
3. Realizar classificação.

Sem necessidade de gerar texto.

---

# BERT

O modelo escolhido para isso é o BERT.

BERT significa:

```text id="6wwj7d"
Bidirectional Encoder Representations from Transformers
```

---

# Origem do BERT

Modelo open source criado pelo Google.

Baseado na arquitetura Transformer apresentada no paper:

```text id="m7ylqm"
Attention Is All You Need (2017)
```

---

# Importância histórica

O BERT foi um dos modelos que iniciou a revolução dos modelos de linguagem modernos.

A partir dele surgiram diversos modelos, incluindo:

* GPT
* Llama
* Phi
* Outros LLMs atuais

---

# Arquitetura Transformer

BERT utiliza a mesma ideia fundamental empregada pelos modelos modernos:

```text id="rrg3hb"
Transformers
```

Essa arquitetura permite:

* Entender contexto.
* Capturar relações entre palavras.
* Interpretar linguagem natural de maneira eficiente.

---

# Diferença entre BERT e GPT

## BERT

Focado em:

* Entendimento do texto.
* Classificação.
* Extração de informação.
* Análise de sentimentos.
* Hate Speech Detection.

Não é especializado em gerar texto.

---

## GPT

Focado em:

* Entendimento do texto.
* Geração de texto.
* Conversação.
* Produção de conteúdo.

---

# Comparação

| Modelo | Entende texto | Gera texto |
| ------ | ------------- | ---------- |
| BERT   | ✅             | ❌          |
| GPT    | ✅             | ✅          |
| Llama  | ✅             | ✅          |
| Phi    | ✅             | ✅          |

---

# Pipeline do caso de uso

```text id="e7gwje"
Comentário
        ↓
BERT
        ↓
Classificação
        ↓
Hate Speech
ou
No Hate Speech
```

---

# Relação com IA Generativa

No início da trilha foi apresentado:

```text id="j1mvmi"
IA Generativa = Deep Learning + Redes Neurais
```

Os Transformers são uma arquitetura de rede neural que permitiu a evolução dos modelos de linguagem modernos.

---

# Evolução histórica

```text id="r5xtk8"
Attention Is All You Need (2017)
            ↓
Transformers
            ↓
BERT
            ↓
GPT
            ↓
Llama
            ↓
Phi
            ↓
LLMs atuais
```

---

# Estratégia recomendada

```text id="7gj0dx"
Problema
    ↓
Prompt Engineering
    ↓
RAG
    ↓
LLM
    ↓
SLM
    ↓
Modelos especializados (BERT)
```

---

# Pontos importantes

* Nem toda tarefa exige geração de texto.
* Classificação é diferente de geração.
* LLMs podem ser exagerados para alguns problemas.
* BERT é especializado em compreensão de texto.
* BERT foi um dos primeiros grandes modelos baseados em Transformers.
* A mesma arquitetura utilizada pelo BERT deu origem aos LLMs modernos.
* Para tarefas como Hate Speech Detection, um modelo especializado pode ser mais eficiente e muito mais barato.


# Alternativas aos LLMs

## Aula 03 - Preparando o ambiente com Google Colab e Hugging Face

## Objetivo

Configurar um ambiente gratuito para realizar Fine-Tuning de modelos menores (como o BERT), utilizando:

* Google Colab
* GPU gratuita
* Hugging Face

---

# Fine-Tuning local

Ao contrário das abordagens anteriores (OpenAI e Bedrock), agora o treinamento poderá ser executado:

* Na própria máquina.
* Na CPU.
* Em GPU gratuita do Google Colab.

Como o modelo é mais leve, não é necessário utilizar uma infraestrutura robusta.

---

# Google Colab

O Google Colab é um ambiente de notebooks hospedado pelo Google.

Permite:

* Executar código Python.
* Utilizar GPUs gratuitas.
* Salvar arquivos no Google Drive.
* Compartilhar notebooks.
* Trabalhar de forma semelhante ao Jupyter Notebook.

---

# Acesso ao Colab

Abrir:

```text
colab.research.google.com
```

É necessário apenas possuir uma conta Google.

---

# Recursos disponíveis

### CPU

Disponível gratuitamente.

---

### GPU

Disponível gratuitamente.

Embora não seja uma GPU muito poderosa, é suficiente para diversos experimentos e Fine-Tuning de modelos menores.

---

### Planos pagos

Possibilitam acesso a:

* GPUs mais fortes.
* Mais memória RAM.
* Maior tempo de execução.

---

# Criando um notebook

No Colab:

```text
New Notebook
```

Nome utilizado na aula:

```text
finetuning-bert
```

---

# Persistência dos dados

O ambiente do Colab é temporário.

Ao encerrar a sessão, os arquivos locais são perdidos.

Existem duas opções para persistência:

## Google Drive

Salvar arquivos diretamente no Drive.

---

## Hugging Face

Publicar o modelo treinado no Hugging Face.

Foi a opção escolhida na aula.

---

# Hugging Face

O Hugging Face funciona como um repositório para modelos de Machine Learning.

Assim como o GitHub hospeda código, o Hugging Face hospeda:

* Modelos
* Datasets
* Spaces
* Aplicações de IA

---

# Criando uma conta

Criar uma conta no Hugging Face.

Depois acessar:

```text
Settings
    ↓
Access Tokens
```

---

# Criando um Access Token

Criar um token com permissão de escrita:

```text
Write Permission
```

Esse token será utilizado para publicar o modelo treinado.

---

# Objetivo

Ao final do treinamento, o modelo será enviado para o Hugging Face e poderá ser compartilhado com outras pessoas.

Da mesma forma que empresas e usuários publicam seus próprios modelos.

---

# Login no Hugging Face pelo notebook

Importar:

```python
from huggingface_hub import notebook_login
```

Executar:

```python
notebook_login()
```

---

# Processo de autenticação

1. O notebook solicitará o token.
2. Informar o Access Token criado anteriormente.
3. Realizar o login.

Após isso:

```text
Login successful
```

indica que o notebook está autenticado com o Hugging Face.

---

# Fluxo da arquitetura

```text
Google Colab
        ↓
Fine-Tuning do modelo
        ↓
Modelo treinado
        ↓
Hugging Face
        ↓
Compartilhamento e reutilização
```

---

# Comparação com as aulas anteriores

## OpenAI

```text
Dataset
    ↓
Upload
    ↓
Fine-Tuning
```

---

## Amazon Bedrock

```text
Dataset
    ↓
S3
    ↓
Fine-Tuning
    ↓
Provisioned Throughput
```

---

## Google Colab + Hugging Face

```text
Dataset
    ↓
Google Colab
    ↓
Fine-Tuning local
    ↓
Hugging Face
```

---

# Vantagens

### Baixo custo

Pode ser realizado gratuitamente.

---

### GPU gratuita

Disponível diretamente no Colab.

---

### Maior controle

O treinamento acontece localmente.

---

### Compartilhamento

O modelo pode ser publicado no Hugging Face.

---

### Reprodutibilidade

Outras pessoas podem reutilizar o modelo.

---

# Pontos importantes

* O Google Colab é uma alternativa gratuita para treinamento.
* O ambiente é temporário.
* O Hugging Face será utilizado para armazenar o modelo.
* É necessário criar um Access Token com permissão de escrita.
* A autenticação é feita utilizando:

```python
from huggingface_hub import notebook_login

notebook_login()
```

* O modelo treinado poderá ser compartilhado publicamente.



# Alternativas aos LLMs

## Aula 04 - Preparando o dataset para o Fine-Tuning do BERT

## Objetivo

Configurar o ambiente no Google Colab e carregar os datasets de treinamento e teste que serão utilizados no Fine-Tuning do BERT.

---

# Instalando as bibliotecas

Instalar:

```python
%%capture

!pip install transformers
!pip install datasets
!pip install evaluate
```

---

## Uso do %%capture

```python
%%capture
```

Serve apenas para ocultar o output da instalação dos pacotes.

Sem ele:

* Centenas de linhas aparecem na tela.

Com ele:

* Apenas os três pontos (`...`) são mostrados.

---

# Bibliotecas utilizadas

## transformers

Biblioteca da Hugging Face para trabalhar com modelos pré-treinados.

Será utilizada para:

* Tokenizer
* BERT
* Fine-Tuning

---

## datasets

Responsável pelo carregamento e manipulação dos datasets.

---

## evaluate

Utilizada para calcular métricas de avaliação.

---

# Importando as bibliotecas

```python
from datasets import load_dataset

from transformers import (
    AutoTokenizer
)

import os
```

---

# Google Colab

O Colab possui um gerenciador de arquivos na lateral esquerda:

```text
Files
```

---

# Upload dos arquivos

Arrastar os arquivos para o painel:

```text
training.jsonl
validation.jsonl
```

Após o upload, os arquivos ficam disponíveis no ambiente do notebook.

---

# Reutilizando os datasets anteriores

Os mesmos datasets utilizados no Fine-Tuning do GPT e do Bedrock serão reutilizados.

Arquivos:

* training.jsonl
* validation.jsonl

---

# Diferença em relação às aulas anteriores

## OpenAI e Bedrock

Utilizavam dois arquivos separados:

```text
training.jsonl
validation.jsonl
```

---

## BERT

Também utiliza os dois conjuntos de dados, porém através do objeto Dataset da biblioteca Hugging Face.

---

# Carregando os dados

```python
dataset = load_dataset(
    "json",
    data_files={
        "train": "/content/training.jsonl",
        "test": "/content/validation.jsonl"
    }
)
```

---

# Estrutura do Dataset

```python
print(dataset)
```

Resultado:

```text
DatasetDict({
    train: Dataset({
        features: ['input', 'output'],
        num_rows: 453
    })

    test: Dataset({
        features: ['input', 'output'],
        num_rows: 114
    })
})
```

---

# Quantidade de exemplos

## Treinamento

```text
453 exemplos
```

---

## Teste

```text
114 exemplos
```

---

# Features presentes

Cada exemplo possui:

```text
input
output
```

Onde:

### input

Texto do comentário.

Exemplo:

```text
Esse comentário é horrível.
```

---

### output

Classe esperada.

Exemplo:

```text
hate speech
```

ou

```text
no hate speech
```

---

# Fluxo da aula

```text
training.jsonl
validation.jsonl
        ↓
Upload para o Colab
        ↓
load_dataset()
        ↓
DatasetDict
        ↓
train
453 exemplos
        ↓
test
114 exemplos
```

---

# Comparação com as abordagens anteriores

## OpenAI

```text
Dataset JSONL
        ↓
Upload na plataforma
        ↓
Fine-Tuning
```

---

## AWS Bedrock

```text
Dataset JSONL
        ↓
S3
        ↓
Fine-Tuning
```

---

## BERT + Hugging Face

```text
Dataset JSONL
        ↓
Google Colab
        ↓
load_dataset()
        ↓
DatasetDict
        ↓
Fine-Tuning
```

---

# Pontos importantes

* Os mesmos dados usados no GPT e Bedrock serão reutilizados.
* O Google Colab permite upload direto dos arquivos.
* A biblioteca `datasets` faz o carregamento dos dados.
* O objeto retornado é um `DatasetDict`.
* Existem dois conjuntos:

  * train
    * test
* O conjunto de treino possui 453 exemplos.
* O conjunto de teste possui 114 exemplos.
* A estrutura dos dados continua sendo:

```text
input → comentário
output → classe esperada
```


# Alternativas aos LLMs

## Aula 05 - Tokenização e preparação dos dados para o BERT

## Objetivo

Preparar os dados para o Fine-Tuning do BERT, realizando:

* Carregamento do tokenizer.
* Conversão dos textos em tokens.
* Conversão das classes para valores numéricos.
* Construção do dataset final para treinamento.

---

# Modelo utilizado

Será utilizado:

```python
bert-base-uncased
```

Criando um checkpoint:

```python
CHECKPOINT = "bert-base-uncased"
```

---

# Tokenizer

Carregando o tokenizer:

```python
from transformers import AutoTokenizer

TOKENIZER = AutoTokenizer.from_pretrained(CHECKPOINT)
```

---

# Função do Tokenizer

O tokenizer é responsável por:

1. Receber texto.
2. Dividir em tokens.
3. Converter palavras em números.
4. Produzir a representação que será utilizada pelo modelo.

Fluxo:

```text
Texto
    ↓
Tokenizer
    ↓
Tokens
    ↓
IDs numéricos
    ↓
BERT
```

---

# Conversão das labels

No dataset original:

```text
hate speech
no hate speech
```

Para treinamento, o BERT espera números.

Mapeamento:

```python
MAP_DICT = {
    "hate speech": 0,
    "no hate speech": 1
}
```

---

# Criando a função transform_labels()

```python
def transform_labels(label_output):

    result = []

    for label in label_output:
        result.append(MAP_DICT[label])

    return result
```

---

# Objetivo da transformação

Antes:

```text
output = "hate speech"
```

Depois:

```text
0
```

Antes:

```text
output = "no hate speech"
```

Depois:

```text
1
```

---

# Função de tokenização

```python
def tokenizer_function(example):

    return TOKENIZER(
        example["input"],
        padding=True,
        truncation=True
    )
```

---

# Parâmetros utilizados

## padding=True

Adiciona preenchimento para que todas as sequências tenham tamanho compatível.

---

## truncation=True

Corta textos muito grandes.

---

# Aplicando o tokenizer ao dataset

```python
tokenized_dataset = dataset.map(
    tokenizer_function
)
```

A operação é realizada em:

* train
* test

---

# Transformando as labels

Após tokenizar:

```python
tokenized_dataset = tokenized_dataset.map(
    transform_labels
)
```

Agora:

* input → tokens
* output → números

---

# Data Collector

Será utilizado posteriormente no treinamento.

Importando:

```python
from transformers import DataCollatorWithPadding
```

Criando:

```python
data_collator = DataCollatorWithPadding(
    tokenizer=TOKENIZER
)
```

---

# Função do DataCollator

Responsável por:

* Agrupar batches.
* Fazer padding dinâmico.
* Preparar os dados para treinamento.

---

# Pipeline completo

## Dataset original

```text
input:
"Seu comentário é horrível"

output:
"hate speech"
```

↓

## Tokenização

```text
"Seu comentário é horrível"
↓
Tokenizer
↓
[101, 587, 982, ...]
```

↓

## Conversão da classe

```text
"hate speech"
↓
0
```

↓

## Dataset final

```text
input_ids:
[101, 587, 982, ...]

label:
0
```

---

# Aplicação do map()

Primeiro:

```python
dataset.map(tokenizer_function)
```

Tokeniza todos os textos.

Depois:

```python
dataset.map(transform_labels)
```

Converte todas as labels para números.

---

# Fluxo da aula

```text
Dataset
(input, output)
            ↓
Tokenizer
            ↓
input_ids
            ↓
Transform Labels
            ↓
0 ou 1
            ↓
DataCollator
            ↓
Dataset pronto para treino
```

---

# Comparação com GPT e Bedrock

## GPT e Bedrock

Formato esperado:

```json
{
    "input": "...",
    "output": "hate speech"
}
```

---

## BERT

Formato esperado:

```python
{
    "input_ids": [...],
    "label": 0
}
```

---

# Pontos importantes

* Modelo utilizado:

```python
bert-base-uncased
```

* O tokenizer converte texto em números.
* O BERT trabalha com IDs numéricos, não com strings.
* As classes foram convertidas:

```text
hate speech → 0
no hate speech → 1
```

* Foi utilizado:

```python
padding=True
truncation=True
```

* O `map()` foi utilizado para processar todos os exemplos.
* O `DataCollatorWithPadding` será usado no treinamento.



# Aula 06 - Treinando o BERT

Nesta aula começamos efetivamente o Fine-Tuning do modelo **BERT**, configurando os parâmetros de treinamento, carregando o modelo de classificação e executando o treinamento.

---

## Importando bibliotecas

```python
from transformers import (
    TrainingArguments,
    Trainer,
    AutoModelForSequenceClassification
)

import numpy as np
import evaluate
```

---

## Definindo onde salvar os resultados

```python
output_dir = "bertHateSpeechTest"
```

Essa pasta será utilizada para armazenar:

* checkpoints do modelo;
* logs;
* resultados do treinamento.

---

## Configurando os parâmetros do treinamento

```python
training_args = TrainingArguments(
    output_dir=output_dir,
    num_train_epochs=3,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    weight_decay=0.01,
    logging_steps=100,
    evaluation_strategy="steps",
    eval_steps=200,
    save_steps=200,
    save_total_limit=2,
    load_best_model_at_end=True,
    metric_for_best_model="accuracy",
    report_to="none"
)
```

### Principais parâmetros

| Parâmetro                       | Descrição                                        |
| ------------------------------- | ------------------------------------------------ |
| `num_train_epochs=3`            | Número de épocas do treinamento                  |
| `per_device_train_batch_size=8` | Batch size de treino                             |
| `per_device_eval_batch_size=8`  | Batch size da avaliação                          |
| `weight_decay=0.01`             | Regularização para reduzir overfitting           |
| `eval_steps=200`                | Avalia o modelo a cada 200 passos                |
| `save_steps=200`                | Salva checkpoints a cada 200 passos              |
| `save_total_limit=2`            | Mantém apenas os dois últimos checkpoints        |
| `load_best_model_at_end=True`   | Carrega automaticamente o melhor modelo no final |

---

## Carregando o modelo BERT

Enquanto anteriormente carregamos apenas o tokenizer, agora carregamos o modelo de classificação:

```python
model = AutoModelForSequenceClassification.from_pretrained(
    CHECKPOINT
)
```

Checkpoint utilizado:

```python
CHECKPOINT = "bert-base-uncased"
```

---

## Carregando a métrica de avaliação

```python
metric = evaluate.load("accuracy")
```

---

## Criando a função de métricas

```python
def compute_metrics(eval_pred):

    logits, labels = eval_pred

    predictions = np.argmax(
        logits,
        axis=-1
    )

    return metric.compute(
        predictions=predictions,
        references=labels
    )
```

Essa função é responsável por calcular a **Accuracy** do modelo.

---

## Criando o Trainer

```python
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset["train"],
    eval_dataset=tokenized_dataset["test"],
    data_collator=data_collator,
    tokenizer=TOKENIZER,
    compute_metrics=compute_metrics
)
```

### Componentes utilizados

* **model** → BERT carregado.
* **args** → parâmetros do treinamento.
* **train_dataset** → dataset de treino.
* **eval_dataset** → dataset de validação.
* **data_collator** → responsável pelo batching.
* **tokenizer** → tokenizer do BERT.
* **compute_metrics** → cálculo da acurácia.

---

## Iniciando o treinamento

```python
trainer.train()
```

Durante o treinamento:

* são executadas 3 épocas;
* checkpoints são salvos;
* avaliações são realizadas periodicamente;
* o melhor modelo é mantido.

---

## Avaliando o modelo

```python
trainer.evaluate()
```

Resultado obtido:

```text
eval_accuracy ≈ 0.75
```

Ou seja, aproximadamente:

* **75% de acurácia**

---

## Fluxo do treinamento

```text
Dataset
    ↓
Tokenização
    ↓
Transformação das labels
    ↓
AutoModelForSequenceClassification
    ↓
TrainingArguments
    ↓
Trainer
    ↓
trainer.train()
    ↓
Modelo Fine-Tuned
    ↓
trainer.evaluate()
    ↓
Accuracy ≈ 75%
```

---

## Resumo

Nesta aula:

* carregamos o modelo `bert-base-uncased`;
* configuramos os parâmetros do treinamento;
* definimos a métrica de avaliação;
* criamos o objeto `Trainer`;
* executamos o Fine-Tuning do modelo;
* avaliamos o resultado final.

**Accuracy obtida:** aproximadamente **75%**.


# Aula 07 - Salvando e Publicando o Modelo no Hugging Face

Após o treinamento, o modelo ainda está disponível apenas na sessão atual do Colab. Como o ambiente é temporário, é necessário salvar o modelo e enviá-lo para o Hugging Face Hub.

---

## Salvando o modelo

O modelo treinado pode ser salvo localmente:

```python
trainer.save_model()
```

---

## Publicando o modelo no Hugging Face

Podemos enviar o modelo diretamente para o Hugging Face Hub utilizando:

```python
trainer.push_to_hub(
    "seu_usuario/model-hate"
)
```

Exemplo:

```python
trainer.push_to_hub(
    "danielsoria/model-hate"
)
```

Após a execução, o modelo ficará disponível em:

```
https://huggingface.co/seu_usuario/model-hate
```

---

## O que é enviado para o Hub?

Além dos pesos do modelo, o Hugging Face também salva:

- Configurações do modelo;
- Tokenizer;
- Métricas do treinamento;
- Loss;
- Accuracy;
- Arquivos necessários para reutilização do modelo.

---

# Utilizando o modelo treinado

Depois de publicado, o modelo pode ser carregado em qualquer projeto através da biblioteca Transformers.

## Importando a pipeline

```python
from transformers import pipeline
```

---

## Carregando o modelo do Hub

```python
pipe = pipeline(
    "text-classification",
    model="seu_usuario/model-hate"
)
```

Exemplo:

```python
pipe = pipeline(
    "text-classification",
    model="danielsoria/model-hate"
)
```

---

## Fazendo previsões

Basta enviar uma string para o modelo:

```python
pipe(
    "Seu comentário aqui"
)
```

Exemplo:

```python
pipe(
    "Esse comentário é um exemplo para classificação."
)
```

Saída:

```python
[
    {
        "label": "LABEL_0",
        "score": 0.90
    }
]
```

---

## Interpretação do resultado

### Label

Durante o treinamento foi definido:

```python
{
    "hateSpeech": 0,
    "noHateSpeech": 1
}
```

Assim:

| Label | Significado |
|---------|------------|
| LABEL_0 | Hate Speech |
| LABEL_1 | No Hate Speech |

---

### Score

Representa a confiança da predição.

Exemplo:

```python
{
    "label": "LABEL_0",
    "score": 0.90
}
```

Significa:

- Classe prevista: `LABEL_0`
- Confiança da previsão: **90%**

---

# Fluxo completo

```text
Dataset
    ↓
Tokenização
    ↓
Transformação das labels
    ↓
BERT (bert-base-uncased)
    ↓
Trainer.train()
    ↓
Modelo Fine-Tuned
    ↓
Trainer.evaluate()
    ↓
Accuracy ≈ 75%
    ↓
trainer.save_model()
    ↓
trainer.push_to_hub()
    ↓
Hugging Face Hub
    ↓
pipeline()
    ↓
Inferência
```

---

# Conclusões

## Fine-Tuning em LLMs

- Mais caro;
- Requer maior poder computacional;
- Nem sempre é necessário.

## Fine-Tuning em SLMs

- Mais barato;
- Pode ser executado localmente;
- Menor consumo de recursos.

## Fine-Tuning em modelos de linguagem como BERT

- Excelente para tarefas de classificação;
- Não precisa gerar texto;
- Mais eficiente para problemas específicos;
- Pode ser treinado gratuitamente com Google Colab;
- Fácil distribuição através do Hugging Face.

---

# Principais tecnologias utilizadas

- Google Colab
- Hugging Face Hub
- Transformers
- Datasets
- Evaluate
- NumPy
- BERT (`bert-base-uncased`)
- Trainer API

---

# Resultado Final

Foi realizado o Fine-Tuning de um modelo BERT para classificação de comentários em:

- **Hate Speech**
- **No Hate Speech**

O modelo foi treinado, avaliado e disponibilizado no Hugging Face, podendo ser reutilizado posteriormente através da `pipeline()` da biblioteca Transformers.
---

# Rodando localmente sem Hugging Face Hub

O notebook da aula foi pensado para Google Colab e para publicar o modelo no Hugging Face Hub. Localmente, o push para o Hub não é obrigatório.

## Formato correto do dataset para BERT

O notebook BERT espera arquivos JSONL com as colunas `input` e `output`:

```json
{"input": "texto do comentário", "output": "Hate Speech"}
```

ou:

```json
{"input": "texto do comentário", "output": "No Hate Speech"}
```

Esse formato é diferente do formato chat usado em OpenAI/Bedrock:

```json
{"message": [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]}
```

Para gerar o dataset no formato certo, use o notebook:

```text
../01 Dataset/dataset-prep-bert.ipynb
```

Ele gera os arquivos esperados pelo notebook BERT:

```text
train.jsonl
validation.jsonl
```

## Carregando o dataset

No notebook BERT, carregue os arquivos locais assim:

```python
dataset = load_dataset(
    "json",
    data_files={
        "train": "train.jsonl",
        "test": "validation.jsonl",
    },
)
```

O resultado esperado é:

```text
DatasetDict({
    train: Dataset({
        features: ['input', 'output'],
        num_rows: 453
    })
    test: Dataset({
        features: ['input', 'output'],
        num_rows: 114
    })
})
```

Se aparecer `KeyError: 'input'`, o arquivo provavelmente está no formato chat (`message`) em vez do formato BERT (`input`/`output`).

## Tokenização e labels

Use duas classes:

```python
map_dict = {
    "No Hate Speech": 0,
    "Hate Speech": 1,
}
```

Tokenização:

```python
def transform_labels(batch):
    return {"label": [map_dict[label] for label in batch["output"]]}


def tokenize_function(batch):
    return tokenizer(batch["input"], truncation=True)


tokenized_dataset = dataset.map(tokenize_function, batched=True)
tokenized_dataset = tokenized_dataset.map(
    transform_labels,
    batched=True,
    remove_columns=["input", "output"],
)
```

O dataset tokenizado deve ficar com colunas parecidas com:

```text
['input_ids', 'token_type_ids', 'attention_mask', 'label']
```

## TrainingArguments para rodar local

Configuração recomendada para rodar localmente:

```python
training_args = TrainingArguments(
    output_dir="./bert-hate-speech-test",
    num_train_epochs=3,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    learning_rate=2e-5,
    weight_decay=0.01,
    eval_strategy="epoch",
    save_strategy="epoch",
    logging_strategy="steps",
    logging_steps=20,
    load_best_model_at_end=True,
    metric_for_best_model="accuracy",
    report_to="none",
    dataloader_pin_memory=False,
)
```

Notas:

- `logging_dir` foi removido porque versões novas do `transformers` avisam que ele está deprecated.
- `eval_strategy` substitui o nome antigo `evaluation_strategy` em versões novas.
- `dataloader_pin_memory=False` evita warning no Mac/MPS.
- `report_to="none"` evita integração automática com TensorBoard, Weights & Biases etc.

## Avisos esperados

Ao carregar o modelo:

```python
model = AutoModelForSequenceClassification.from_pretrained(
    checkpoint,
    num_labels=2,
)
```

Pode aparecer um relatório com pesos `UNEXPECTED` e `MISSING`.

Isso é esperado. O checkpoint `bert-base-uncased` original não foi treinado para a sua classificação de hate speech. O corpo do BERT é reaproveitado e a camada `classifier` é criada do zero para aprender durante o fine-tuning.

No Mac, durante `trainer.train()` ou `trainer.evaluate()`, pode aparecer:

```text
pin_memory argument is set as true but not supported on MPS
```

Se `dataloader_pin_memory=False` estiver configurado, esse warning deve sumir. Se aparecer e o treino continuar funcionando, ele não indica falha no treinamento.

## Salvando e usando localmente

Não é obrigatório fazer `push_to_hub`.

Para salvar localmente:

```python
trainer.save_model("./bert-hate-speech-local")
tokenizer.save_pretrained("./bert-hate-speech-local")
```

Para usar depois com `pipeline` apontando para a pasta local:

```python
from transformers import pipeline

pipe = pipeline(
    "text-classification",
    model="./bert-hate-speech-local",
    tokenizer="./bert-hate-speech-local",
)

pipe("Seu comentário aqui")
```

Use `trainer.push_to_hub(...)` apenas se quiser publicar o modelo no Hugging Face Hub ou reutilizá-lo em outro computador por meio de `usuario/nome-do-modelo`.
