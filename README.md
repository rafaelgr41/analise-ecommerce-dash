# Dashboard de Análise de E-commerce

Projeto desenvolvido durante o curso de Análise de Dados, com o objetivo de aplicar técnicas de visualização de dados utilizando Python, Plotly e Dash.

## Sobre o projeto

O projeto utiliza o conjunto de dados `ecommerce_estatistica.csv` para apresentar diferentes visualizações que auxiliam na análise dos produtos e de suas características.

A aplicação foi desenvolvida utilizando Dash, permitindo visualizar os gráficos através de uma interface web.

## Visualizações

O dashboard apresenta os seguintes gráficos:

- Histograma da distribuição dos preços dos produtos;
- Gráfico de dispersão entre preço e quantidade vendida;
- Mapa de calor com a correlação entre variáveis numéricas;
- Gráfico de barras com as 10 marcas com maior quantidade de produtos;
- Gráfico de pizza com a distribuição dos produtos por gênero;
- Gráfico de densidade das notas dos produtos;
- Gráfico de regressão entre preço e quantidade vendida.

## Tecnologias utilizadas

- Python
- Pandas
- Plotly
- Dash
- SciPy

## Arquivos do projeto

- `app.py` — código da aplicação Dash;
- `ecommerce_estatistica.csv` — conjunto de dados utilizado na análise;
- `analyse_graficos_ecommerce.ipynb` — notebook desenvolvido no módulo anterior;
- `README.md` — documentação do projeto.

## Como executar

Instale as dependências necessárias:

```bash
pip install pandas plotly dash scipy statsmodels