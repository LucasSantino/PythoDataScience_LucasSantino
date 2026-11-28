'''
Ex 7) Utilizando a lista de dicionários desenvolvida na atividade anterior, 
calcule e exiba:
● O valor total de cada venda, multiplicando a quantidade pelo preço 
unitário.
● O faturamento total da empresa.
● A quantidade total de produtos vendidos.
'''


vendas = []

#novas variavies adicionadas 
faturamento_total = 0
quantidade_total = 0

for i in range(3):
    venda = {}

    print(f"\nCadastro da {i + 1}ª venda")

    venda["nome_produto"] = input("Digite o nome do produto: ")
    venda["quantidade"] = int(input("Digite a quantidade vendida: "))
    venda["preco_unitario"] = float(input("Digite o preço unitário: R$ "))
    vendas.append(venda)

print("\nVendas cadastradas com sucesso:")

for i, venda in enumerate(vendas):

    # Valor total de cada venda
    valor_total_venda = venda['quantidade'] * venda['preco_unitario']

    # Faturamento total da empresa
    faturamento_total += valor_total_venda

    # Quantidade total de produtos vendidos
    quantidade_total += venda["quantidade"]

    print(f"\nVenda {i + 1}")
    print(f"Produto: {venda['nome_produto']}")
    print(f"Quantidade vendida: {venda['quantidade']}")
    print(f"Preço unitário: R$ {venda['preco_unitario']:.2f}")

print("\n Informações gerais")
print(f"Valor total da venda: R$ {valor_total_venda:.2f}")
print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Quantidade total de produtos vendidos: {quantidade_total}")
