'''
Ex 9) A empresa deseja identificar qual registro de venda apresentou o 
maior valor financeiro.
Desenvolva uma função denominada identificar_maior_venda(vendas) que 
receba a lista de vendas e retorne:
● O nome do produto associado à maior venda.
● O valor total dessa venda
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


# Função para identificar a maior venda
def identificar_maior_venda(vendas):
    maior_venda = vendas[0]
    maior_valor = maior_venda["quantidade"] * maior_venda["preco_unitario"]

    for venda in vendas:
        valor_venda = venda["quantidade"] * venda["preco_unitario"]

        if valor_venda > maior_valor:
            maior_valor = valor_venda
            maior_venda = venda

    return maior_venda["nome_produto"], maior_valor


vendas = []

for i in range(3):
    venda = {}

    print(f"\nCadastro da {i + 1}ª venda")

    venda["nome_produto"] = input("Digite o nome do produto: ")
    venda["quantidade"] = int(input("Digite a quantidade vendida: "))
    venda["preco_unitario"] = float(input("Digite o preço unitário: R$ "))

    vendas.append(venda)


print("\nVendas cadastradas com sucesso")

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


# Exibição da maior venda
nome_produto, valor = identificar_maior_venda(vendas)

print("\nMaior venda:")
print(f"Produto: {nome_produto}")
print(f"Valor total da venda: R$ {valor:.2f}")
