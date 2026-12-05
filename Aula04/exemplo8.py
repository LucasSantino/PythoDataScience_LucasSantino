'''
Exemplo com pandas e biblioteca potly
Exemplo 8 - Gráfico de area - px.area
'''
#Importação das bibliotecas
import pandas as pd
import plotly.express as px
df = pd.read_csv("basededados/vendas_industriais_500.csv")

dados = df.groupby("mes", as_index=False)["faturamento_rs"].sum()
dados = dados.sort_values("mes")

fig = px.area( #grafico de area
    dados,
    x="mes",
    y="faturamento_rs",
    title="Composição do faturamento mensal"
)

fig.show()