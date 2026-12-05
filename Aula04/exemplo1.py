'''
Exemplo com pandas e biblioteca potly
'''

import pandas as pd
import plotly.express as px

df = pd.read_csv("basededados/vendas_industriais_500.csv")

print(df.head())

#Criando o gráfico de barras com a biblioteca Plotly
# cria um agrupamento de valores do faturamento dos produtos e realiza a soma
dados = df.groupby("produto",as_index=False)["faturamento_rs"].sum() 

# cria a variavel figura para armazenar o gráfico
fig = px.bar(dados,x="produto",y="faturamento_rs",color ="produto", title = "Faturamento total por produto",
             text_auto = True)

#Alterando o tamanho da fonte do grafico
fig.update_layout(
    title_font_size=26,
    xaxis_title_font_size=20,
    yaxis_title_font_size=20,
    xaxis_tickfont_size=16,
    yaxis_tickfont_size=16,
    legend_font_size=16,
    legend_title_font_size=18
)

#Atualiza os traços do grafico
fig.update_traces(textfont_size=36)
fig.show()
