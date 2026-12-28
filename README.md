# 🔴⚫ Flamengo Data 2026

**Análise de dados esportivos com Python, Pandas, PostgreSQL e Excel.**

O Flamengo Data 2026 é um projeto de análise de dados desenvolvido com o objetivo de explorar informações cadastrais, demográficas e estatísticas do elenco do Clube de Regatas do Flamengo na temporada de 2026.

A solução combina modelagem relacional, consultas SQL, análise exploratória com Python e visualização de dados com Excel, transformando dados em indicadores que permitem compreender a composição do elenco, a produtividade dos jogadores e o desempenho ofensivo por posição.

> Projeto desenvolvido para fins de estudo e portfólio nas áreas de Análise de Dados, Ciência de Dados e Banco de Dados.

---

## 📊 Visão geral

O projeto trabalha com três frentes principais:

- **Engenharia e organização de dados:** estruturação das informações em PostgreSQL, utilizando tabelas relacionais, chaves primárias, chaves estrangeiras e restrições de integridade.
- **Análise de dados:** exploração das informações com Pandas, desenvolvendo rankings, indicadores estatísticos e análises comparativas.
- **Visualização de dados:** construção de dashboards, análises individuais e tabelas dinâmicas utilizando Microsoft Excel.

## 🎯 Objetivos

- Desenvolver uma estrutura relacional para armazenar informações do elenco.
- Aplicar conceitos de modelagem de banco de dados.
- Desenvolver consultas SQL para extração de informações.
- Utilizar Pandas para manipulação e análise de dados.
- Identificar padrões demográficos e estatísticos.
- Comparar a produtividade dos jogadores individualmente e por posição.
- Transformar dados esportivos em informações relevantes.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento das análises |
| Pandas | Manipulação e exploração dos dados |
| PostgreSQL | Armazenamento relacional |
| SQL | Consultas e análises estatísticas |
| pgAdmin 4 | Administração do banco |
| Excel | Análise, tabelas dinâmicas e dashboards |
| CSV | Armazenamento e intercâmbio dos dados |
| Git / GitHub | Versionamento e documentação |

---

## 📁 Estrutura do projeto

```text
flamengo-data2026/
│
├── assets/
│   ├── agrupamento_idade.png
│   ├── analises_python.png
│   ├── estatisticas_gerais.png
│   ├── media_gols_por_partida.png
│   └── percentual_por_posicao.png
│
├── code/
│   ├── app.py
│   └── functions.py
│
├── data/
│   └── flamengo_elenco_completo_2026.csv
│
├── database/
│   ├── tables.sql
│   ├── inserts.sql
│   └── excel/
│       ├── Planilha.xlsx
│       ├── dashboard.png
│       ├── analise_individual.png
│       ├── elenco_completo.png
│       └── tabela_dinamica.png
│
├── scripts/
│   ├── analise_demografica.sql
│   ├── analise_estatistica.sql
│   ├── analise_individual.sql
│   └── analise_por_posicao.sql
│
├── requirements.txt
├── LICENSE
└── README.md
```

### Organização dos diretórios

- `assets/`: imagens e registros visuais das análises.
- `code/`: aplicação Python e funções desenvolvidas com Pandas.
- `data/`: base de dados do elenco em formato CSV.
- `database/`: scripts de criação e alimentação do banco PostgreSQL, além dos arquivos de análise desenvolvidos no Excel.
- `database/excel/`: planilha, dashboard e registros visuais das análises realizadas no Excel.
- `scripts/`: consultas SQL organizadas por categoria.

---

## 🗄️ Modelagem do banco de dados

O banco foi estruturado utilizando duas tabelas principais: `JOGADORES` e `POSICOES`.

### Tabela POSICOES

Responsável por armazenar as posições dos atletas, evitando repetições desnecessárias.

| Campo | Descrição |
|---|---|
| ID_POSICAO | Chave primária |
| NOME_POSICAO | Nome da posição |

### Tabela JOGADORES

Armazena as informações cadastrais e estatísticas individuais dos atletas.

| Campo | Descrição |
|---|---|
| ID_JOGADOR | Chave primária |
| NOME_JOGADOR | Nome do atleta |
| IDADE | Idade |
| ID_POSICAO | Chave estrangeira |
| NACIONALIDADE | Nacionalidade |
| PARTIDAS | Partidas disputadas |
| GOLS | Gols marcados |
| ASSISTENCIAS | Assistências realizadas |
| PARTICIPACOES_GERAIS | Total de gols e assistências |

**Relacionamento:** uma posição pode estar associada a diversos jogadores (1:N).

O modelo também contempla restrições de integridade, incluindo validações para idade, partidas, gols, assistências e consistência das participações gerais.

Regra de negócio:

`PARTICIPACOES_GERAIS = GOLS + ASSISTENCIAS`

---

## 📈 Análises desenvolvidas

O projeto contempla diferentes categorias de exploração dos dados.

### 1. Análises individuais

- Ranking dos maiores artilheiros.
- Ranking dos maiores assistentes.
- Jogadores com mais participações em gols (G+A).
- Média de gols por partida.
- Média de assistências por partida.
- Identificação de jogadores sem participações ofensivas.
- Comparação entre gols e assistências.

### 2. Análises por posição

- Quantidade de jogadores por posição.
- Média de idade por posição.
- Média de gols e assistências.
- Média de participações ofensivas.
- Posição com maior contribuição ofensiva.
- Participação percentual de cada posição nos gols.
- Identificação dos defensores com maior contribuição ofensiva.

### 3. Análises demográficas

- Idade média do elenco.
- Identificação dos jogadores mais jovens e mais velhos.
- Distribuição de jogadores por idade.
- Distribuição por nacionalidade.
- Participação ofensiva agrupada por nacionalidade.
- Produtividade ofensiva por faixa etária.

### 4. Análises estatísticas

Aplicação de medidas estatísticas descritivas:

- Média aritmética.
- Moda.
- Mediana.
- Amplitude.
- Variância populacional.
- Desvio-padrão populacional.

As medidas são utilizadas para investigar a distribuição dos indicadores e a dispersão dos resultados entre jogadores de diferentes posições.

---

## 🐍 Análises com Python e Pandas

O projeto também conta com uma aplicação interativa executada diretamente pelo terminal.

Atualmente, o sistema disponibiliza dez opções de análise:

| Nº | Análise |
|---|---|
| 01 | Dados gerais do elenco |
| 02 | Maiores artilheiros |
| 03 | Maiores assistentes |
| 04 | Maiores participações em G+A |
| 05 | Média de gols por partida |
| 06 | Média de assistências por partida |
| 07 | Produtividade média por posição |
| 08 | Distribuição por nacionalidade |
| 09 | Ranking de idade |
| 10 | Média de idade por posição |

### Principais recursos do Pandas utilizados

- `read_csv()`: importação dos dados.
- `sort_values()`: ordenação de registros.
- `groupby()`: agrupamento por categorias.
- `agg()`: agregação de indicadores.
- `mean()`: cálculo de médias.
- `value_counts()`: contagem de ocorrências.
- `DataFrame()`: estruturação de resultados.
- `head()`: seleção dos primeiros registros.

---

## 📊 Análises com Excel

O projeto também conta com uma etapa de análise desenvolvida no Microsoft Excel, utilizando a planilha do elenco para organizar os dados, explorar indicadores e construir visualizações.

As análises incluem:

- Dashboard com indicadores gerais do elenco.
- Análise individual dos jogadores.
- Tabela dinâmica para exploração e consolidação dos dados.
- Visualização do elenco completo.

### Planilha utilizada

A planilha contém os dados do elenco utilizados nas análises e visualizações desenvolvidas no Excel.

**[📗 Acessar planilha Flamengo Data 2026](https://1drv.ms/x/c/b552435bb5968cec/IQAhN5BuLxH6Ro22hDz8C0qdAXZsjEsCyNG-X8etni1_31o?e=NgrYvs)**

### Dashboard desenvolvido no Excel

O dashboard reúne indicadores gerais do elenco, incluindo total de gols, jogadores que marcaram, artilheiro da equipe, distribuição por nacionalidade e análise de gols por posição.

![Dashboard Flamengo Data 2026 - Excel](database/excel/dashboard.png)

---

## 🖥️ Registros visuais do projeto

As imagens a seguir apresentam registros de execução, processamento e resultados das análises desenvolvidas.

### Execução das análises em Python

![Execução das análises com Python e Pandas](assets/analises_python.png)

### Estatísticas gerais do elenco

![Resultados das análises estatísticas gerais](assets/estatisticas_gerais.png)

### Agrupamento e distribuição etária

![Distribuição de jogadores por idade](assets/agrupamento_idade.png)

### Média de gols por partida

![Análise de média de gols por partida](assets/media_gols_por_partida.png)

### Participação percentual por posição

![Participação percentual das posições nos gols do elenco](assets/percentual_por_posicao.png)

---

## ⚙️ Instalação e execução

### Pré-requisitos

- Python 3.10 ou superior.
- PostgreSQL.
- pgAdmin 4.
- Git.

### 1. Clonar o repositório

```bash
git clone https://github.com/allansouza07/flamengo-data2026.git
```

Acesse o diretório:

```bash
cd flamengo-data2026
```

### 2. Criar um ambiente virtual

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

Para executar as análises Python:

```bash
pip install pandas
```

### 4. Executar a aplicação

Na raiz do projeto:

```bash
python code/app.py
```

O menu será apresentado no terminal, permitindo selecionar a análise desejada.

### 5. Configurar o PostgreSQL

1. Abra o pgAdmin 4.
2. Crie um novo banco de dados, por exemplo, `flamengo_data2026`.
3. Abra o Query Tool.
4. Utilize `database/tables.sql` para criar as tabelas.
5. Utilize `database/inserts.sql` para inserir os registros.
6. Execute os arquivos SQL da pasta `scripts/` para realizar as consultas.

**Observação:** os scripts SQL atuais possuem cabeçalhos em aspas triplas e comentários iniciados por `#`, que precisam ser ajustados para a sintaxe PostgreSQL antes da execução. Utilize `--` para comentários SQL e remova os cabeçalhos em formato Python.

---

## 📄 Base de dados

O arquivo principal utilizado nas análises com Pandas é:

[`flamengo_elenco_completo_2026.csv`](data/flamengo_elenco_completo_2026.csv)

A base contempla as seguintes informações:

- Nome do jogador.
- Idade.
- Posição.
- Nacionalidade.
- Partidas.
- Gols.
- Assistências.
- Participações gerais.

As informações são utilizadas tanto nas análises exploratórias em Python quanto como referência para a estruturação do banco relacional.

### Considerações sobre os dados

Os resultados dependem da qualidade e da atualização dos registros disponíveis. A base não representa uma integração automática com fontes esportivas externas.

É importante validar a consistência dos valores, especialmente a relação entre gols, assistências e participações gerais, antes de utilizar os resultados em análises comparativas.

---

## 🚀 Melhorias futuras

O projeto pode evoluir com novas funcionalidades e aprofundamento das análises:

- Integração direta entre PostgreSQL e Pandas.
- Automatização da atualização da base.
- Análises de eficiência ofensiva por partida.
- Comparações individuais entre atletas da mesma posição.
- Correlação entre idade e produtividade.
- Identificação de jogadores subestimados.
- Análise de concentração ofensiva do elenco.
- Desenvolvimento de gráficos com Matplotlib.
- Criação de um dashboard interativo com Streamlit ou Power BI.
- Inclusão de indicadores defensivos e métricas avançadas de desempenho.

---

## 👨‍💻 Autor

**Allan Souza**

Estudante de Análise e Desenvolvimento de Sistemas, com interesse em Análise de Dados, Ciência de Dados e desenvolvimento de soluções orientadas a dados.

[![GitHub](https://img.shields.io/badge/GitHub-allansouza07-181717?style=for-the-badge&logo=github)](https://github.com/allansouza07)

---

## 📜 Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais informações.

---

<p align="center">
  Desenvolvido com Python, Pandas, PostgreSQL e Excel.
  <br>
  <strong>Flamengo Data 2026</strong> 🔴⚫
</p>
:::
