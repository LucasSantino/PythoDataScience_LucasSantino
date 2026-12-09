'''
Exercício 2 - Análise de vendas por setor e cliente
Uma empresa comercial possui clientes distribuídos em 
diferentes setores. O departamento comercial deseja 
analisar os valores das vendas realizadas e identificar quais 
setores apresentam maior faturamento.
Desenvolva um programa que organize os dados utilizando 
Pandas e apresente um gráfico de barras com o faturamento 
total por setor.

Perguntas
a)Qual setor apresentou o maior faturamento?
b)Qual setor apresentou o menor faturamento?
c)Qual cliente realizou a compra de maior valor?
d)Como calcular o faturamento total da empresa utilizando 
df["vendas"].sum()?
e)Como calcular a média das vendas por setor utilizando 
groupby() e mean()?
'''

#Importação das bibliotecas
import pandas as pd
import matplotlib.pyplot as plt


#Criação do Dataframe
dados = {
    "cliente": ["C1", "C2", "C3", "C4", "C5",
                "C6", "C7", "C8", "C9", "C10"],
    "setor": ["Tecnologia", "Indústria", "Comércio",
              "Tecnologia", "Indústria", "Comércio",
              "Tecnologia", "Indústria", "Comércio",
              "Tecnologia"],
    "vendas": [1500, 2500, 1200, 3000, 4500,
               2000, 3500, 5000, 2800, 4000]
}

df = pd.DataFrame(dados)
print(df.head())


faturamento_setor = df.groupby("setor")["vendas"].sum()

# Gráfico de barras
plt.figure(figsize=(10, 5))
faturamento_setor.plot(kind="bar")
plt.title("Faturamento Total por Setor")
plt.xlabel("Setores")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.show()

# A) Maior faturamento
print("\nMaior faturamento:", faturamento_setor.max())
print("Setor:", faturamento_setor.idxmax())

# B) Menor faturamento
print("\nMenor faturamento:", faturamento_setor.min())
print("Setor:", faturamento_setor.idxmin())

# C) Cliente com maior compra
print("\nMaior venda:", df["vendas"].max())
print("Cliente:", df.loc[df["vendas"].idxmax(), "cliente"])

# D) Faturamento total
print("\nFaturamento total:", df["vendas"].sum())

# E) Média das vendas por setor
print("\nMédia de vendas por setor:")
print(df.groupby("setor")["vendas"].mean())
