'''
Exercício 1 - Crie uma pasta chama Aula01-Ex1
Uma indústria utiliza sensores para monitorar a temperatura de 
uma máquina durante seu funcionamento. Os registros são 
coletados em intervalos de uma hora.
Desenvolva um programa em Python que organize os dados em 
um DataFrame e apresente um gráfico de linhas, permitindo 
visualizar a variação da temperatura ao longo do tempo.

)Em qual horário foi registrada a maior temperatura?
b) Qual foi a menor temperatura registrada?
c) Em qual intervalo ocorreu a maior elevação de temperatura?
d)Como calcular a temperatura média utilizando 
df["temperatura"].mean()?
'''

#Importação das bibliotecas
import pandas as pd
import matplotlib.pyplot as plt

# Criação do dataframe
dados = {
    "horario": ["08:00", "09:00", "10:00", "11:00", "12:00",
                "13:00", "14:00", "15:00"],
    "temperatura": [22, 24, 27, 25, 30, 32, 28, 26]
}

df = pd.DataFrame(dados)

# Gráfico
plt.figure(figsize=(10, 5))
plt.plot(df["horario"], df["temperatura"], marker="o")

plt.title("Variação da Temperatura da Máquina")
plt.xlabel("Horário")
plt.ylabel("Temperatura (°C)")
plt.grid()
plt.show()

# A) Maior temperatura
print("Maior temperatura:", df["temperatura"].max())
print("Horário:", df.loc[df["temperatura"].idxmax(), "horario"])

# B) Menor temperatura
print("Menor temperatura:", df["temperatura"].min())

# C) Maior elevação
df["variacao"] = df["temperatura"].diff()

print("Maior elevação:", df["variacao"].max())
print("Horário:", df.loc[df["variacao"].idxmax(), "horario"])

# D) Média
print("Temperatura média:", df["temperatura"].mean())