'''
Exercício 4 - Análise da produção por turno
Calcule a quantidade total de peças produzidas e defeituosas em 
cada turno de trabalho.
Construa um gráfico de setores para representar a distribuição da 
produção por turno.
Calcule também o percentual de peças defeituosas de cada turno.
Questão para análise: qual turno apresentou a menor taxa de 
defeitos?
Conceitos: groupby(), sum(), criação de colunas e px.pie
'''

#Importação das bibliotecas:
import pandas as pd
import plotly.express as px

#Importação do Dataframe:
df=pd.read_csv("../basededados/usinagem.csv")
print("\nInformações do DataFrame: ")
print(df.head())


#Agrupamento dos dados por turno e calcculo do total de peças produzidas e defeituosas
producao_turno = df.groupby("turno").agg(
    pecas_produzidas = ("pecas_produzidas", "sum"),
    pecas_defeituosas=("pecas_defeituosas", "sum")
)

# Criando uma coluna com o percentual de peças defeituosas
producao_turno["percentual_defeitos"] = (
    producao_turno["pecas_defeituosas"] /
    producao_turno["pecas_produzidas"]
) * 100

# Identificando o turno com menor taxa de defeitos
turno_menor_defeito = producao_turno["percentual_defeitos"].idxmin()
menor_taxa_defeitos = producao_turno["percentual_defeitos"].min()



# Exibição dos resultados:
print(f"\nProdução total por turno: {producao_turno}")
print(f"\nTurno com menor taxa de defeitos: {turno_menor_defeito}")
print(f"Percentual de defeitos: {menor_taxa_defeitos:.2f}%")


fig = px.pie(#gráfico de setores
    producao_turno,
    names=producao_turno.index,
    values="pecas_produzidas",
    title="Distribuição da produção por turno",
    color_discrete_sequence=px.colors.qualitative.Set2
)

fig.update_traces(textinfo="label+percent+value")
fig.show()

'''
Questão para análise: qual turno apresentou a menor taxa de 
defeitos?
R: O turno da tarde apresentou a menor taxa de defeitos, aproximadamente 4.38% de percentual.
'''
