# Desafio Fine-tuning

Uma grande rede varejista que vende produtos domésticos deseja melhorar o atendimento ao cliente automatizando a 
classificação das mensagens enviadas ao seu Bot de Atendimento. Para isso, você deve realizar o fine-tuning de 
um **modelo de linguagem (SLM)**, como **BERT ou outro de sua preferência**, utilizando os datasets fornecidos.

# **Objetivo**

Seu desafio é treinar um modelo capaz de classificar mensagens de clientes em **duas categorias**:

- **"venda"**: Quando a mensagem está relacionada à intenção de compra de um produto.
- **"suporte"**: Quando a mensagem está relacionada a dúvidas ou problemas com um produto.

# **Dados**

Você utilizará dois arquivos JSONL contendo exemplos reais de mensagens de clientes:

- **treino.jsonl**: Conjunto maior para um treinamento mais robusto.
- **teste.jsonl**: Conjunto menor, útil para testes rápidos ou validação.

`{"prompt": "Olá, gostaria de fazer a aquisição do novo produto", "completion": "venda"}
{"prompt": "tudo bom, queria verificar como funciona a TV Smart x0912", "completion": "suporte"}`

*obs: O banco de dados fornecido foi gerado de forma **sintética**, exclusivamente para este desafio. Ele não representa 
interações reais de clientes, sendo idealizado apenas para fins didáticos e de desenvolvimento.*

### Arquivos a serem utilizados

treino.jsonl

teste.jsonl

# **Recomendação de Ambiente**

Para facilitar a execução do desafio, **recomenda-se utilizar o Google Colab**. Ele oferece um ambiente pronto 
para machine learning, com suporte a GPUs gratuitas e integração com bibliotecas 
como **Hugging Face Transformers, TensorFlow e PyTorch**. Além disso, o Google Colab permite carregar 
diretamente os datasets e compartilhar notebooks facilmente.

# Solução

Nós disponibilizamos também uma possível solução para esse desafio. Porém, tente se desafiar e resolver o exercício 
antes de olhar a solução.

# Resolução

### **Resumo da Resolução do Desafio de Fine-Tuning**

O notebook realiza o **fine-tuning** de um modelo **BERT** para classificar mensagens de atendimento ao cliente em duas 
categorias: **"suporte"** (quando há dúvidas ou problemas com produtos) e **"venda"** (quando há intenção de compra).

A solução segue os seguintes passos:

1. **Configuração do ambiente**
    - Instalação das bibliotecas **Hugging Face Transformers, Datasets, Torch e Evaluate**.
    - Login no **Hugging Face Hub** para acessar modelos pré-treinados.
2. **Carregamento e preparação dos dados**
    - Os datasets de treinamento e teste são carregados de arquivos JSONL.
    - As mensagens são organizadas em um formato adequado para treinamento, separando **"input"** (texto da mensagem) e **"output"** (rótulo da classe).
3. **Tokenização e transformação das labels**
    - Usa-se o **tokenizador do modelo BERT** para processar os textos.
    - Os rótulos ("suporte" e "venda") são convertidos em valores numéricos (0 e 1).
    - Aplica-se **Data Collator** para garantir que os inputs tenham o mesmo tamanho.
4. **Treinamento do modelo**
    - Configuração dos **hiperparâmetros**: 5 épocas, batch size de 8, salvamento do melhor modelo e logging periódico.
    - Criação do **modelo BERT para classificação de texto** com duas classes.
    - Treinamento usando a biblioteca **Trainer** do Hugging Face.
5. **Avaliação do modelo**
    - O modelo é testado usando a métrica **accuracy** para verificar seu desempenho.
    - Ele pode ser utilizado posteriormente para prever novas mensagens de clientes.