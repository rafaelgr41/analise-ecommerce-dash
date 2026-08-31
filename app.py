import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from scipy.stats import gaussian_kde
from dash import Dash, dcc, html


# ============================================================
# LEITURA DOS DADOS
# ============================================================

df = pd.read_csv('ecommerce_estatistica.csv')


# ============================================================
# TRATAMENTO DOS DADOS
# ============================================================

# Converter a quantidade de vendas para valores numéricos
# Exemplos: +10mil -> 10000 | +50mil -> 50000

df['Qtd_Vendidos'] = (
    df['Qtd_Vendidos']
    .astype(str)
    .str.replace('+', '', regex=False)
    .str.replace('mil', '000', regex=False)
)

df['Qtd_Vendidos'] = pd.to_numeric(
    df['Qtd_Vendidos'],
    errors='coerce'
)


# ============================================================
# CRIAÇÃO DA APLICAÇÃO DASH
# ============================================================

app = Dash(__name__)

app.title = 'Análise de E-commerce'


# ============================================================
# 1. HISTOGRAMA
# ============================================================

fig_histograma = px.histogram(
    df,
    x='Preço',
    nbins=30,
    title='Distribuição dos Preços dos Produtos'
)

fig_histograma.update_layout(
    xaxis_title='Preço (R$)',
    yaxis_title='Quantidade de Produtos'
)


# ============================================================
# 2. GRÁFICO DE DISPERSÃO
# ============================================================

fig_dispersao = px.scatter(
    df,
    x='Preço',
    y='Qtd_Vendidos',
    title='Relação entre Preço e Quantidade Vendida'
)

fig_dispersao.update_layout(
    xaxis_title='Preço (R$)',
    yaxis_title='Quantidade Vendida'
)


# ============================================================
# 3. MAPA DE CALOR
# ============================================================

colunas_numericas = [
    'Nota',
    'N_Avaliações',
    'Desconto',
    'Qtd_Vendidos',
    'Preço'
]

correlacao = df[colunas_numericas].corr()

fig_heatmap = px.imshow(
    correlacao,
    text_auto='.2f',
    title='Mapa de Calor das Correlações'
)

fig_heatmap.update_layout(
    xaxis_title='Variáveis',
    yaxis_title='Variáveis'
)


# ============================================================
# 4. GRÁFICO DE BARRAS
# ============================================================

top_marcas = (
    df['Marca']
    .value_counts()
    .head(10)
    .reset_index()
)

top_marcas.columns = ['Marca', 'Quantidade']

fig_barras = px.bar(
    top_marcas,
    x='Marca',
    y='Quantidade',
    title='Top 10 Marcas por Quantidade de Produtos'
)

fig_barras.update_layout(
    xaxis_title='Marca',
    yaxis_title='Quantidade de Produtos'
)


# ============================================================
# 5. GRÁFICO DE PIZZA
# ============================================================

genero = (
    df['Gênero']
    .value_counts()
    .reset_index()
)

genero.columns = ['Gênero', 'Quantidade']

fig_pizza = px.pie(
    genero,
    names='Gênero',
    values='Quantidade',
    title='Distribuição dos Produtos por Gênero'
)


# ============================================================
# 6. GRÁFICO DE DENSIDADE
# ============================================================

notas = df['Nota'].dropna()

kde = gaussian_kde(notas)

x_densidade = np.linspace(
    notas.min(),
    notas.max(),
    200
)

y_densidade = kde(x_densidade)

fig_densidade = go.Figure()

fig_densidade.add_trace(
    go.Scatter(
        x=x_densidade,
        y=y_densidade,
        mode='lines',
        fill='tozeroy',
        name='Densidade'
    )
)

fig_densidade.update_layout(
    title='Densidade das Notas dos Produtos',
    xaxis_title='Nota',
    yaxis_title='Densidade'
)


# ============================================================
# 7. GRÁFICO DE REGRESSÃO
# ============================================================

fig_regressao = px.scatter(
    df,
    x='Preço',
    y='Qtd_Vendidos',
    trendline='ols',
    title='Regressão entre Preço e Quantidade Vendida'
)

fig_regressao.update_layout(
    xaxis_title='Preço (R$)',
    yaxis_title='Quantidade Vendida'
)


# ============================================================
# LAYOUT DA APLICAÇÃO
# ============================================================

app.layout = html.Div([

    html.H1(
        'Dashboard de Análise de E-commerce',
        style={
            'textAlign': 'center'
        }
    ),

    html.P(
        'Visualização dos principais indicadores e relações '
        'encontradas no conjunto de dados.',
        style={
            'textAlign': 'center'
        }
    ),

    dcc.Graph(
        figure=fig_histograma
    ),

    dcc.Graph(
        figure=fig_dispersao
    ),

    dcc.Graph(
        figure=fig_heatmap
    ),

    dcc.Graph(
        figure=fig_barras
    ),

    dcc.Graph(
        figure=fig_pizza
    ),

    dcc.Graph(
        figure=fig_densidade
    ),

    dcc.Graph(
        figure=fig_regressao
    )

])


# ============================================================
# EXECUÇÃO DA APLICAÇÃO
# ============================================================

if __name__ == '__main__':
    app.run(debug=True)