'''
Exemplo com pandas e biblioteca potly
Exemplo 4 - Grafico de Setores - px.pie
'''
#Importação das bibliotecas
import pandas as pd
import plotly.express as px
df = pd.read_csv("basededados/vendas_industriais_500.csv")


dados = df.groupby("produto", as_index=False)["faturamento_rs"].sum()
fig = px.pie(
    dados,
    names="produto",
    values="faturamento_rs",
    title="Participação no faturamento"
)

fig.show()

