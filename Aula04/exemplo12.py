'''
Exemplo com pandas e biblioteca potly
Exemplo 12 - Gráfico de dispersão - px.scatter
'''
#Importação das bibliotecas
import pandas as pd 
import plotly.express as px 

df = pd.read_csv('basededados/vendas_industriais_500.csv')
print(df.head(5))

# grafico de dispersção para todos os produtos
fig = px.scatter( #grafico de dispersão
    df,
    x ='unidades_vendidas',
    y = 'faturamento_rs',
    color = 'produto',
    title = "Quantidade vendidas x Faturamento")

fig.show()
