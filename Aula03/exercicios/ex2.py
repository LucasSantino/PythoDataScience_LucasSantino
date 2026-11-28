'''
Ex 2) Utilizando a lista de vendas desenvolvida na atividade anterior, 
implemente um programa que apresente os seguintes indicadores:
● Valor total das vendas.
● Valor médio das vendas.
● Maior valor de venda.
● Menor valor de venda.
Exemplo de dados:
vendas = [150, 350, 280, 500, 720]
'''

vendas = []

for i in range(5):
    valor = float(input(f"Digite o valor da {i+1}°venda:"))
    vendas.append(valor)

print("\nVendas cadastradas com sucesso:", vendas)

#indicadores:
valor_total = sum(vendas)
valor_medio = valor_total / len(vendas)
maior_valor = max(vendas)
menor_valor = min(vendas)

print(f"Valor Total: R$ {valor_total:.2f}")
print(f"Valor médio de vendas: R$ {valor_medio:.2f}")
print(f"Valor maior de vendas: R$ {maior_valor:.2f}")
print(f"Valor menor de vendas: R$ {menor_valor:.2f}")



