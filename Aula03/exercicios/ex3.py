'''
Ex 3)  A empresa deseja identificar quais vendas atingiram a 
meta comercial estabelecida de R$ 500,00 por venda.
Utilizando uma lista e estruturas de repetição e condicionais, 
desenvolva um programa que permita:
● Exibir as vendas que atingiram a meta.
● Exibir as vendas que não atingiram a meta.
● Contabilizar quantas vendas atingiram a meta.
● Calcular o percentual de vendas que atingiram a meta.
'''


vendas = []

for i in range(5):
    valor = float(input("Digite o valor da venda:"))
    vendas.append(valor)

meta = 500
atingiram = 0

print("\nAnalise das vendas:")

for valor in vendas:
    if valor >= 500:
        print(f"Venda acima da meta: R$ {valor:.2f}")
        atingiram += 1
    else:
        print(f"Venda abaixo da meta: R$ {valor:.2f}")

percentual_vendas = (atingiram / len(vendas)) * 100

print("\nResultado:")
print(f"Vendas que atingiram a meta: {atingiram}")
print(f"Percentual de vendas que atingiram as vendas: {percentual_vendas:.2f}%")



