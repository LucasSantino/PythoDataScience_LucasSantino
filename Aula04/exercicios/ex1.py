'''
Exercício 1 - Importação e exploração dos dados
Desenvolva um programa em Python capaz de:
- Importar o arquivo usinagem utilizando Pandas.
- Exibir os dez primeiros registros.
- Exibir a quantidade de linhas e colunas.
- Identificar os tipos de dados.
- Verificar a existência de valores nulos.
- Apresentar um resumo estatístico.
Conceitos: read_csv(), head(), shape, info(), isnull() e 
describe()
'''

#Importação das Bibliotecas:
import pandas as pd
import plotly.express as px

#Importação do dataframe:
df = pd.read_csv("../basededados/usinagem.csv")

#Exibição dos resultados: 
print("\nExibição dos 10 primeirto registros:")
print(df.head(10))
print("\nQuantidade de linhas e colunas presentes no DataFrame:")
print("Linhas e Colunas:", df.shape)
print("\nIndentificando os Tipos de Dados:")
print(df.info)
print("\nVericação de valores nulos:")
print(df.isnull().sum())
print("\nResumo estatistico:")
print(df.describe())


