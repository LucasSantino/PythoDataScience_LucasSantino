'''
Exemplo com pandas e biblioteca plotly
Exemplo com grafico de barras HORIZONTAL
'''

import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))
# grafico de barras horizontal
dados1 = df.groupby("produto",as_index=False)["unidades_vendidas"].sum()
# Grafico de barras horizontal
fig = px.bar(dados1,x="unidades_vendidas",y="produto",color ="produto",orientation="h", 
             title = "Quantidade vendida por produto",color_discrete_sequence=["blue"],
             text_auto = True)
# color_discrete_sequence para definir uma unica cor para o gráfico
fig.show()