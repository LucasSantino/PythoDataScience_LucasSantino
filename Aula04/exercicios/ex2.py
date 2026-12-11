'''
Exercício 2 – Indicadores de produção da base de dados 
usinagem
Calcule e apresente os seguintes indicadores industriais:
- Temperatura média de operação.
- Velocidade média de rotação.
- Tempo médio de ciclo.
- Temperatura máxima registrada.
- Quantidade total de peças produzidas.
- Quantidade total de peças defeituosas.
- Quantidade total de peças aprovadas.
- Percentual geral de peças defeituosas.
'''

#Importação das biblotecas
import pandas as pd
import plotly.express as px

#Imprtação do DataFrame
df =  pd.read_csv("../basededados/usinagem.csv")
print("\nInformações do datagrame:")
print(df.head())

#media dos indicadores
temperatura_media = df["temperatura_c"].mean()
rotacao_media = df["rotacao_rpm"].mean()
tempo_ciclo_medio = df["tempo_ciclo_min"].mean()
temperatura_maxima = df["temperatura_c"].max()

#total de peças 
total_produzido = df["pecas_produzidas"].sum()
total_defeituoso = df["pecas_defeituosas"].sum()
total_aprovado = total_produzido - total_defeituoso

#prcentual geral das peças defeituosas
percentual_geral = (total_defeituoso / total_produzido) * 100 

# Taxa de defeitos por máquina
producao_maquina = df.groupby("maquina")["pecas_produzidas"].sum()
defeitos_maquina = df.groupby("maquina")["pecas_defeituosas"].sum()

taxa_defeitos_maquina = (defeitos_maquina / producao_maquina) * 100


# Exibição dos resultados
print(f"\nTemperatura média da operação: {temperatura_media:.2f} °C")
print(f"\nVelocidade média de rotação: {rotacao_media:.2f} RPM")
print(f"\nTempo médio de ciclo: {tempo_ciclo_medio:.2f} minutos")
print(f"\nTemperatura máxima registrada: {temperatura_maxima:.2f} °C")
print(f"\nQuantidade total de peças produzidas: {total_produzido}")
print(f"\nQuantidade total de peças defeituosas: {total_defeituoso}")
print(f"\nQuantidade total de peças aprovadas: {total_aprovado}")
print(f"\nPercentual geral de peças defeituosas: {percentual_geral:.2f}%")
print(f"\nTaxa de defeitos por máquina:\n{taxa_defeitos_maquina}")


