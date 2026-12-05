'''
Exemplo com pandas e biblioteca potly
Exemplo 4 - Grafico de Rosca - Donut Chart
'''
#Importação das bibliotecas
import pandas as pd
import plotly.express as px
df = pd.read_csv("basededados/vendas_industriais_500.csv")

# grafico donut chart
dados = df.groupby("produto",as_index=False)["unidades_vendidas"].sum()
fig = px.pie(
    dados,
    names = "produto",
    values = "unidades_vendidas",
    hole = 0.5,
    title = "Distribuição das unidades vendidas")

fig.show()

