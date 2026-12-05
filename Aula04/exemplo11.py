'''
Exemplo com pandas e biblioteca potly
Exemplo 11 - Gráfico de boxplot - px.box
'''
#Importação das bibliotecas
import pandas as pd 
import plotly.express as px 

df = pd.read_csv('basededados/vendas_industriais_500.csv')
print(df.head(5))

# grafico boxplot para todos os produtos
fig = px.box( #grafico boxplot
    df,
    x ='produto',
    y = 'faturamento_rs',
    color = 'produto',
    points = 'outliers',
    title = "Distribuição do faturamento por produto")

fig.show()
