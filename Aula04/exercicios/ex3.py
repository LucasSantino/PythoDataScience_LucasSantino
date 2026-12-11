'''
Exercício 3 - Produtividade por máquina
Agrupe os dados por máquina CNC e calcule a quantidade total de 
peças produzidas por cada equipamento.
Construa um gráfico de barras utilizando Plotly.
O gráfico deverá apresentar título, valores nas barras e uma cor 
diferente para cada máquina.
Questão para análise: qual máquina apresentou a maior produção 
total?
Conceitos: groupby(), sum() e px.bar().
'''

#Importação das bibliotecas:
import pandas as pd
import plotly.express as px

#Importação do Dataframe:
df = pd.read_csv("../basededados/usinagem.csv")
print("\nInformações do dataframe:")
print(df.head())


#Agrupando os dados por maquinas cnc e calculando  a quantidade total de peças produzidas por cada equipamento.
producao_maquina = df.groupby("maquina")["pecas_produzidas"].sum()

#Identificação da maquina com maior produção
maquina_maior_producao = producao_maquina.idxmax()
maior_producao = producao_maquina.max()


#Exibicão dos resultados:
print(f"\nProdução total por maquinas: {producao_maquina}")
print(f"\nMaquina com maior producão: {maquina_maior_producao}")
print(f"Quantidade produzida: {maior_producao} peças")

fig = px.bar( #grafico de barras
    x=producao_maquina.index,
    y=producao_maquina.values,
    title="Produção total por maquinas CNC",
    labels={
        "x": "Máquinas CNC",
        "y": "Quantidade de peças produzidas"
    },
    color=producao_maquina.index,
    text=producao_maquina.values,
    color_discrete_sequence=px.colors.qualitative.Set2
    
)

fig.update_traces(textposition="outside")
fig.show()


'''
Questão para análise: qual máquina apresentou a maior produção 
total?
R: A maquina CNC-02 foi a que apresentou a maior produção total, aproximadamente 3233 peças.
'''

