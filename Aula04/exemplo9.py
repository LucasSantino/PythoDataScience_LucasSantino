'''
Exemplo com pandas e biblioteca potly
Exemplo 9 - Gráfico de area - px.histogram
'''
#Importação das bibliotecas
import pandas as pd
import plotly.express as px
df = pd.read_csv("basededados/vendas_industriais_500.csv")

dados = df.groupby("mes", as_index=False)["unidades_vendidas"].sum()
dados = dados.sort_values("mes")

fig = px.histogram( #grafico histograma
    df,
    x="unidades_vendidas",
    nbins=20,
    barmode="overlay",
    opacity=0.7,
    title="Distribuição das quantidades vendidas"
)

fig.show()
