'''
Exemplo com pandas e biblioteca potly
Exemplo 9 - Gráfico histograma - px.histogram
'''
#Importação das bibliotecas
import pandas as pd 
import plotly.express as px 

df = pd.read_csv('basededados/vendas_industriais_500.csv') 

# grafico histograma para todos os produtos
fig = px.histogram( #grafico jistograma
    df,
    x = 'unidades_vendidas',
    color = 'produto',
    nbins =20,
    barmode="overlay",
    title = "Distribuição das quantidades vendidas",
    opacity = 0.7)

fig.show()
