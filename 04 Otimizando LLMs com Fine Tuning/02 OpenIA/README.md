# Módulo 4 — Fine Tuning: Executando na OpenAI

> Curso: IA para Devs | [Repositório do curso](https://github.com/rocketseat-education/ia-para-devs)

---

## O que você vai aprender neste módulo

- Como fazer upload dos arquivos JSONL para a plataforma da OpenAI via API
- Como iniciar um job de Fine Tuning via código Python
- Como acompanhar o progresso no dashboard da OpenAI
- Como testar o modelo fine-tuned no Playground
- Como analisar as métricas e checkpoints do treinamento

---

## Pré-requisito

Este módulo continua direto do módulo anterior (Dataset). Você precisa ter gerado:
- `train.jsonl` — 453 exemplos de treinamento
- `validation.jsonl` — 114 exemplos de validação

---

## Instalação

```bash
pip install openai
```

---

## Passo a passo do Fine Tuning via código

### 1. Configurar conexão com a OpenAI

```python
import os
from openai import OpenAI

os.environ["OPENAI_API_KEY"] = "sua-chave-aqui"

client = OpenAI()
```

> Obtenha sua chave em: **platform.openai.com → Dashboard → API Keys → Create new secret key**

---

### 2. Fazer upload dos arquivos de treinamento

Antes de iniciar o Fine Tuning, os arquivos JSONL precisam ser enviados para a plataforma da OpenAI. Cada arquivo recebe um **ID único** que será usado para referenciar o job.

```python
# Upload do arquivo de treino
training_file = client.files.create(
    file=open("train.jsonl", "rb"),
    purpose="fine-tune"
)

# Upload do arquivo de validação
validation_file = client.files.create(
    file=open("validation.jsonl", "rb"),
    purpose="fine-tune"
)

print(training_file.id)    # ex: file-abc123...
print(validation_file.id)  # ex: file-xyz789...
```

**Por que informar `purpose="fine-tune"`?**

A plataforma da OpenAI aceita arquivos para diferentes finalidades:

| Purpose | Uso |
|---|---|
| `fine-tune` | Dataset para treinar um modelo |
| `assistants` | Arquivo para um Assistant (RAG) |
| `batch` | Arquivo para processamento em lote (batch API) |
| `vision` | Imagens para modelos multimodais |

Informar o propósito correto garante que o arquivo seja validado e processado da forma adequada.

---

### 3. Criar o job de Fine Tuning

```python
job = client.fine_tuning.jobs.create(
    training_file=training_file.id,
    validation_file=validation_file.id,
    model="gpt-3.5-turbo-0125"
)

print(job.id)      # ex: ftjob-abc123...
print(job.status)  # "validating_files" → "queued" → "running" → "succeeded"
```

**Por que `gpt-3.5-turbo-0125`?**

| Modelo | Status | Observação |
|---|---|---|
| `davinci-002` | Descontinuado | Mais barato, mas não disponível |
| `babbage-002` | Descontinuado | Idem |
| `gpt-3.5-turbo-0125` | Disponível | Mais barato entre os modelos atuais |
| `gpt-4o-mini` | Disponível | Melhor qualidade, custo maior |
| `gpt-4o` | Disponível | Melhor qualidade, mais caro |

O `gpt-3.5-turbo-0125` é o ponto de entrada mais econômico para Fine Tuning com os modelos atuais da OpenAI.

---

### 4. Acompanhar o job

O treinamento é **assíncrono** — você inicia o job e a OpenAI processa em background. Para verificar o status:

```python
# Verificar status de um job específico
job_status = client.fine_tuning.jobs.retrieve(job.id)
print(job_status.status)
print(job_status.fine_tuned_model)  # nome do modelo ao finalizar

# Listar eventos do job (logs de progresso)
events = client.fine_tuning.jobs.list_events(fine_tuning_job_id=job.id)
for event in events.data:
    print(event.message)
```

**Estados do job:**

```
validating_files → queued → running → succeeded
                                    ↓
                                  failed
```

Você também pode acompanhar pelo **Dashboard** da OpenAI:
`platform.openai.com → Fine-tuning → [seu job]`

---

### 5. Testar o modelo fine-tuned

Após o job finalizar, o `fine_tuned_model` retorna o nome do novo modelo (ex: `ft:gpt-3.5-turbo-0125:sua-org::abc123`). Use-o como qualquer outro modelo da OpenAI:

```python
response = client.chat.completions.create(
    model=job_status.fine_tuned_model,
    messages=[
        {
            "role": "system",
            "content": "Seu trabalho é classificar os comentários do usuário em hate speech e no hate speech"
        },
        {
            "role": "user",
            "content": "Esse povo não tem lugar nesse país, deveriam sair daqui"
        }
    ],
    temperature=0  # 0 = determinístico, sem variação aleatória
)

print(response.choices[0].message.content)
# "hate speech"
```

**Por que `temperature=0`?**

Para tarefas de classificação, você quer que o modelo sempre responda de forma **consistente e determinística** — sem variação aleatória. Com `temperature=0`, o modelo sempre escolhe o token de maior probabilidade, eliminando respostas diferentes para a mesma entrada.

---

## Testando no Playground

Após o treinamento, você também pode testar o modelo diretamente no playground da OpenAI:

1. **platform.openai.com → Playground**
2. No seletor de modelo, escolha seu modelo fine-tuned (aparece na lista)
3. Configure o **System prompt** com a instrução de classificação
4. Ajuste **Temperature** para 0
5. Envie comentários para classificar

---

## Métricas de treinamento

No dashboard do Fine Tuning, você encontra gráficos com:

| Métrica | O que indica |
|---|---|
| **Training Loss** | Erro no conjunto de treino — deve diminuir com as épocas |
| **Validation Loss** | Erro no conjunto de validação — indica se o modelo generaliza |
| **Training Token Accuracy** | % de tokens corretos no treino |
| **Validation Token Accuracy** | % de tokens corretos na validação |

**O que observar:**
- Se o `training loss` cai mas o `validation loss` sobe → **overfitting** (modelo memorizou os dados de treino mas não generaliza)
- Se os dois caem juntos → bom treinamento

**Checkpoints:** a OpenAI salva versões intermediárias do modelo durante o treinamento. Você pode usar um checkpoint se quiser uma versão anterior antes do fim do treinamento.

---

## Fluxo completo

```
train.jsonl + validation.jsonl
        │
        ▼
client.files.create(purpose="fine-tune")
        │
        ▼
training_file.id + validation_file.id
        │
        ▼
client.fine_tuning.jobs.create(model="gpt-3.5-turbo-0125")
        │
        ▼
job.id  ──► acompanhar no Dashboard ou via API
        │
        ▼ (após "succeeded")
fine_tuned_model = "ft:gpt-3.5-turbo-0125:org::id"
        │
        ▼
client.chat.completions.create(model=fine_tuned_model, temperature=0)
        │
        ▼
"hate speech" / "no hate speech"
```

---

## Próximas aulas do módulo

- Fine Tuning com **AWS Bedrock** (com créditos, alternativa à OpenAI)
- Fine Tuning com **LLaMA localmente** (sem custo de API, usando Google Colab ou máquina própria)
