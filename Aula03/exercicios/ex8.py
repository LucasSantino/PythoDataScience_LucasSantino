'''
Ex 8) Para melhorar a organização e permitir a reutilização do código, 
implemente as seguintes funções:
● calcular_faturamento(vendas): retorna o faturamento total.
● calcular_quantidade(vendas): retorna a quantidade total de 
produtos vendidos.
● calcular_ticket_medio(vendas): retorna o valor médio por 
registro de venda.
As funções deverão receber a lista de vendas como parâmetro e retornar os 
resultados utilizando o comando return.
'''


# Função para calcular o faturamento total
def calcular_faturamento(vendas):
    faturamento = 0

    for venda in vendas:
        valor_venda = venda["quantidade"] * venda["preco_unitario"]
        faturamento += valor_venda

    return faturamento


# Função para calcular a quantidade total de produtos vendidos
def calcular_quantidade(vendas):
    quantidade = 0

    for venda in vendas:
        quantidade += venda["quantidade"]

    return quantidade


# Função para calcular o ticket médio
def calcular_ticket_medio(vendas):
    faturamento = calcular_faturamento(vendas)
    ticket_medio = faturamento / len(vendas)

    return ticket_medio



vendas = []

for i in range(3):
    venda = {}

    print(f"\nCadastro da {i + 1}ª venda")

    venda["nome_produto"] = input("Digite o nome do produto: ")
    venda["quantidade"] = int(input("Digite a quantidade vendida: "))
    venda["preco_unitario"] = float(input("Digite o preço unitário: R$ "))

    vendas.append(venda)



print("\Vendas cadastradas com sucesso")

for i, venda in enumerate(vendas):
    valor_total_venda = venda["quantidade"] * venda["preco_unitario"]

    print(f"\nVenda {i + 1}")
    print(f"Produto: {venda['nome_produto']}")
    print(f"Quantidade vendida: {venda['quantidade']}")
    print(f"Preço unitário: R$ {venda['preco_unitario']:.2f}")
    print(f"Valor total da venda: R$ {valor_total_venda:.2f}")


# Exibição utilizando as funções
print("\nInformações gerais: ")

print(f"Faturamento total: R$ {calcular_faturamento(vendas):.2f}")
print(f"Quantidade total de produtos vendidos: {calcular_quantidade(vendas)}")
print(f"Ticket médio: R$ {calcular_ticket_medio(vendas):.2f}")
