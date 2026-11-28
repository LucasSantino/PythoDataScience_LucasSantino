'''
Ex 1) A empresa precisa armazenar os valores das vendas 
realizadas durante o dia.
Desenvolva um programa em Python que permita:
● Solicitar ao usuário o valor de cinco vendas.
● Armazenar os valores em uma lista.
● Exibir todas as vendas cadastradas.
● Exibir a quantidade de vendas realizadas.
'''

vendas = []

for i in range(5):
    valor = float(input(f"Digite o valor da {i + 1} venda:"))
    vendas.append(valor)

print("\n Vandas cadastradas com sucesso:", vendas)

for valor in vendas: 
    print(f"\n R$ {valor:.2f}")

print(f"\nQuantidade de vendas realizadas: {len(vendas)}")
