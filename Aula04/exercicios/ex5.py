'''
Exercício 5 – Análise dos parâmetros de usinagem
Construa um gráfico de dispersão que permita analisar a relação 
entre a velocidade de rotação e a temperatura de operação das 
máquinas CNC.
Questão para análise: existe uma relação aparente 
entre o aumento da velocidade de rotação e a 
temperatura de operação?
Conceito: px.scatter().
'''

#Importação das bibliotecas:
import pandas as pd
import plotly.express as px

#Importação do Dataframe:
df = pd.read_csv("../basededados/usinagem.csv")
print("Informações do Dataframe:")
print(df.head(10))


#Exibição dos resultados:
fig = px.scatter(#grafico de dispersão
    df,
    x="rotacao_rpm",
    y="temperatura_c",
    title="Relação entre velocidade de rotação e temperatura de operação das maquinas CNC",
    labels={
        "rotacao_rpm": "Valocidade de Rotação (RPM)",
        "temperatura_C": "TEmperatura de operação (C°)"
    },
    color="maquina"
)
fig.show()

'''
Questão para análise: existe uma relação aparente entre o aumento da velocidade de rotação e a temperatura de operação?
R: Não é possível identificar uma relação aparente clara entre o aumento da velocidade de rotação e a temperatura de operação.
 Observando o gráfico, os pontos estão bastante dispersos, indicando que temperaturas altas e baixas ocorrem em diferentes velocidades de rotação.
   Portanto, não há uma tendência evidente de aumento da temperatura conforme a rotação aumenta.
'''
