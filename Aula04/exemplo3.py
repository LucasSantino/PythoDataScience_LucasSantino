'''
Exemplo com pandas e biblioteca potly
Exemplo 3 com grafico de barras - Dicionario de cores
'''

import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))

cores_produtos ={
    "CLP": "#2563EB",
    "Inversor de frequência": "#14B8A6",
    "Motor elétrico": "#F59E0B",
    "Produto A": "#8B5CF6",
    "Sensor indutivo": "#EF4444"
}
# grafico de barras horizontal
dados1 = df.groupby("produto",as_index=False)["unidades_vendidas"].sum()
# Grafico de barras horizontal
fig = px.bar(dados1,x="unidades_vendidas",y="produto",color ="produto",orientation="h", 
             title = "Quantidade vendida por produto",color_discrete_map=cores_produtos,
             text_auto = True)
# O color_discrete_map é permite definir manualmente quais cores serão utilizadas para cada categoria de um gráfico.
fig.show()
