'''
Ex 6)  A empresa precisa registrar diferentes vendas realizadas durante o dia.
Desenvolva um programa que permita cadastrar três vendas, contendo as 
seguintes informações:
● Nome do produto.
● Quantidade vendida.
● Preço unitário.
Cada venda deverá ser representada por um dicionário e armazenada em uma 
lista.
Ao final, exiba todas as vendas cadastradas.
'''



vendas = []

for i in range(3):
    venda = {}

    print(f"\nCadastro da {i + 1}ª venda")

    venda["nome_produto"] = input("Digite o nome do produto: ")
    venda["quantidade"] = int(input("Digite a quantidade vendida: "))
    venda["preco_unitario"] = float(input("Digite o preço unitário: R$ "))
    vendas.append(venda)

print("\nVendas cadastradas com sucesso:")
for i, venda in enumerate(vendas):
    print(f"\nVenda {i + 1}")
    print(f"Produto: {venda['nome_produto']}")
    print(f"Quantidade vendida: {venda['quantidade']}")
    print(f"Preço unitário: R$ {venda['preco_unitario']:.2f}")
