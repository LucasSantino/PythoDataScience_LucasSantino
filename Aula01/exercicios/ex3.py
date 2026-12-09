'''
Exercício 3 - 
Uma empresa de investimentos deseja analisar a evolução 
dos preços das ações de uma companhia negociada na 
Bolsa de Valores.
Durante 10 dias, foram registrados os preços de fechamento 
das ações. O objetivo é utilizar Python, Pandas e Matplotlib 
para organizar os dados e visualizar a variação dos preços 
ao longo do período.

Perguntas
a) Qual foi o maior preço registrado durante os 10 dias?
b)Qual foi o menor preço registrado?
c)Em quais dias ocorreram quedas no preço das ações?
d)Qual foi a média dos preços de fechamento?
e)Se um investidor comprou 100 ações no primeiro dia e vendeu 
todas no último dia, qual seria o lucro obtido, desconsiderando 
taxas e impostos?
'''

#Importação das bibliotecas
import pandas as pd
import matplotlib.pyplot as plt

#Criação do Dataframe
dados = {
    "dia": ["D1", "D2", "D3", "D4", "D5",
            "D6", "D7", "D8", "D9", "D10"],
    "preco": [25.50, 26.20, 25.80, 27.00, 28.50,
              27.80, 29.20, 30.50, 29.80, 31.00]
}
df = pd.DataFrame(dados)
print(df.head())

# Gráfico de linhas
plt.figure(figsize=(10, 5))
plt.plot(df["dia"], df["preco"], marker="o")
plt.title("Evolução dos Preços das Ações")
plt.xlabel("Dias")
plt.ylabel("Preço de Fechamento (R$)")
plt.grid()
plt.show()

# A) Maior preço registrao durante 10 dias
print("\nMaior preço em 10 dias:", df["preco"].max())

# B) Menor preço rergistrado durante 10 dias
print("\nMenor preço em 10 dias:", df["preco"].min())

# C) Dias em que ocorreram quedas
df["variacao"] = df["preco"].diff()
quedas = df[df["variacao"] < 0]
print("\nDias em que ocorreram quedas:")
print(quedas[["dia", "preco", "variacao"]])

# D) Média dos preços de fechamento
print("\nMédia dos preços de fechamento:", df["preco"].mean())

# E) Lucro com 100 ações
preco_compra = df["preco"].iloc[0]
preco_venda = df["preco"].iloc[-1]
quantidade = 100
lucro = (preco_venda - preco_compra) * quantidade
print("\nPreço de compra das 100 ações:", preco_compra)
print("\nPreço de venda das 100 ações:", preco_venda)
print("\nLucro obtido das 100 ações: R$", lucro)