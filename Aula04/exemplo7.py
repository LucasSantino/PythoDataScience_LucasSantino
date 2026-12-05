'''
Exemplo com pandas e biblioteca potly
Exemplo 7 - Gráfico de linhas multiplas - px.line
'''
#Importação das bibliotecas
import pandas as pd
import plotly.express as px
df = pd.read_csv("basededados/vendas_industriais_500.csv")

dados = df.groupby("mes", as_index=False)["faturamento_rs"].sum()
dados = df.sort_values("mes")

fig = px.line(
    dados,
    x="mes",
    y="faturamento_rs",
    color="produto",
    markers=True,
    title="Evolução do faturamento por produto"
)

fig.show()