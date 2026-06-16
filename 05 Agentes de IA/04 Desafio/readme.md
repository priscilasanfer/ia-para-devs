# Desafio Agentes IA

# 🎮 Desafio: Geração de Roteiro e Thumbnails para Vídeos Videogames

## 📌 Descrição

O objetivo deste desafio é criar um sistema automatizado que gere **roteiros** para vídeos no segmento de videogames. Com base no roteiro, o sistema também deve produzir **três opções de thumbnails** inspiradas no conteúdo do vídeo e escolher uma dessas thumbnails. Para isso, recomendamos a biblioteca **Crew AI**, que permite a colaboração de múltiplos agentes com diferentes funções.

## 🛠 Estrutura do Projeto

### 👨‍💻 Agentes

1. **Roteirista de Vídeo**
    - Responsável por pesquisar e elaborar um **roteiro detalhado para um vídeo completo** no YouTube.
    - Possui acesso a ferramentas de pesquisa para enriquecer seu conhecimento.
    - Especialista em **criação de conteúdo e storytelling** para vídeos de games.
2. **Criador de Thumbnail**
    - Utiliza o roteiro gerado para produzir **três opções de thumbnails**.
    - As thumbnails devem ser inspiradas no **conteúdo do vídeo**, destacando elementos visuais atrativos.
    - Designer gráfico com experiência em **thumbnails chamativas para YouTube**.
3. **Revisor**
    - Revisar o texto do roteiro
    - Escrever a versão contendo roteiro + thumbnails

## 🚀 Execução

O sistema pode ser acionado fornecendo um **tema de vídeo**, como por exemplo:

```python
inputs={'query': 'Melhores jogos de 2020'}

```


# Resolução do Desafio: Geração de Roteiro e Thumbnails para Vídeos de Videogames

## 📌 Descrição do Desafio

O objetivo deste desafio foi criar um sistema automatizado que gera **roteiros** para vídeos no segmento de videogames e, com base no roteiro, produzir **três opções de thumbnails** inspiradas no conteúdo do vídeo. O sistema foi desenvolvido utilizando a biblioteca **Crew AI**, que permite a colaboração de múltiplos agentes com diferentes funções.

## 🛠 Estrutura do Projeto

### 👨‍💻 Agentes

1. **Roteirista de Vídeo**
    - Responsável por pesquisar e elaborar um **roteiro detalhado** para um vídeo completo no YouTube.
    - Utiliza ferramentas de pesquisa para enriquecer o conteúdo.
    - Especialista em **criação de conteúdo e storytelling** para vídeos de games.
2. **Criador de Thumbnail**
    - Utiliza o roteiro gerado para produzir **três opções de thumbnails**.
    - As thumbnails são inspiradas no conteúdo do vídeo, destacando elementos visuais atrativos.
    - Designer gráfico com experiência em **thumbnails chamativas para YouTube**.
3. **Revisor**
    - Revisa o texto do roteiro e junta o roteiro final com as opções de thumbnails geradas.

## 🚀 Execução

O sistema foi acionado com o tema **"Melhores jogos de 2020"**, e os agentes trabalharam em conjunto para gerar o roteiro e as thumbnails.

### Passos da Execução:

1. **Pesquisa e Criação do Roteiro**
    - O **Roteirista** pesquisou sobre os melhores jogos de 2020 e criou um roteiro estruturado com Introdução, Tema Principal e Conclusão.
    - O roteiro incluiu jogos como *Animal Crossing: New Horizons*, *Hades*, *The Last of Us Part II* e *Ghost of Tsushima*.
2. **Geração de Thumbnails**
    - O **Criador de Thumbnail** gerou três opções de thumbnails inspiradas no roteiro, utilizando a ferramenta **Dall-E**.
    - Cada thumbnail foi projetada para capturar a essência visual e temática dos jogos mencionados no roteiro.
3. **Revisão e Finalização**
    - O **Revisor** revisou o roteiro e integrou as thumbnails ao conteúdo final.
    - O resultado foi um roteiro completo em formato Markdown, com as imagens das thumbnails incorporadas.

## 📄 Resultado Final

O sistema produziu um roteiro detalhado sobre os melhores jogos de 2020, acompanhado de três thumbnails criativas e atraentes. O roteiro foi estruturado da seguinte forma:

### Roteiro:

- **Introdução**: Apresentação do tema e contexto dos jogos de 2020.
- **Tema Principal**: Discussão detalhada sobre *Animal Crossing: New Horizons*, *Hades*, *The Last of Us Part II* e *Ghost of Tsushima*.
- **Conclusão**: Reflexão sobre o impacto dos jogos de 2020 e sua importância na indústria de videogames.

### Thumbnails:

1. **Animal Crossing: New Horizons**: Uma cena vibrante e colorida de uma vila pacífica, com personagens antropomórficos realizando atividades como pesca e jardinagem.
2. **Hades**: Uma cena de ação intensa, com Zagreus lutando contra criaturas mitológicas em um submundo vibrante e sombrio.
3. **The Last of Us Part II**: Uma cena dramática de Ellie em um cenário pós-apocalíptico, com atmosfera tensa e elementos de um mundo em ruínas.

## 🎯 Conclusão

O desafio foi resolvido com sucesso, demonstrando a eficácia da colaboração entre agentes especializados para a criação de conteúdo automatizado. O sistema é capaz de gerar roteiros de alta qualidade e thumbnails atraentes, otimizando o processo de produção de vídeos para o YouTube.

## Possíveis melhoras para esse tema

---

### 1. **Integração com APIs de Jogos para Dados Atualizados**

- **Melhoria**: Conectar o sistema a APIs de plataformas como Steam, Metacritic ou IGDB para obter informações atualizadas sobre jogos, como avaliações, trailers, notícias e tendências.
- **Benefício**: Isso permitiria que o roteiro fosse mais preciso e relevante, com dados em tempo real, aumentando a credibilidade e o engajamento do conteúdo.

---

### 2. **Personalização de Thumbnails com Ferramentas de Design**

- **Melhoria**: Além do Dall-E, integrar ferramentas de design como Canva ou Adobe Spark para permitir maior personalização das thumbnails (fontes, cores, layouts).
- **Benefício**: Thumbnails mais atraentes e alinhadas com a identidade visual do canal, aumentando a taxa de cliques (CTR) nos vídeos.

---

### 3. **Sistema de Feedback e Aprendizado Contínuo**

- **Melhoria**: Implementar um sistema de feedback onde o usuário possa avaliar o roteiro e as thumbnails, permitindo que o sistema aprenda e se ajuste com base nas preferências do criador.
- **Benefício**: Melhoria contínua na qualidade do conteúdo gerado, com personalização adaptada ao estilo e às necessidades do usuário.

---

# Código Fonte

https://github.com/rocketseat-education/ia-para-devs

https://github.com/rocketseat-education/ia-para-devs/tree/master/AI-AGENT