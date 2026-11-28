'''
Ex 5)  A empresa necessita armazenar informações mais detalhadas sobre 
seus produtos.
Desenvolva um programa que solicite ao usuário:
Código do produto.
Nome do produto.
Categoria.
Preço unitário.
Quantidade em estoque.
Armazene essas informações em um dicionário e, posteriormente, exiba os 
dados cadastrados
'''


produto = {}

produto["codigo"] = input("Digite o código do produto: ")
produto["nome"] = input("Digite o nome do produto: ")
produto["categoria"] = input("Digite a categoria do produto: ")

# Tratamento de erro
while True:
    try:
        produto["preco_uni"] = float(input("Digite o preço unitário do produto: R$ "))

        if produto["preco_uni"] < 0:
            print("Erro: O preço não pode ser negativo!")
        else:
            break

    except ValueError:
        print("Erro: Digite um valor numérico válido!")

# Tratamento de erro
while True:
    try:
        produto["quantidade_estoq"] = int(input("Digite a quantidade em estoque do produto: "))

        if produto["quantidade_estoq"] < 0:
            print("Erro: A quantidade não pode ser negativa!")
        else:
            break

    except ValueError:
        print("Erro: Digite uma quantidade inteira válida!")

print("\nProduto cadastrado com sucesso:")

print(f"Código: {produto['codigo']}")
print(f"Nome: {produto['nome']}")
print(f"Categoria: {produto['categoria']}")
print(f"Preço Unitário: R$ {produto['preco_uni']:.2f}")
print(f"Quantidade disponível no estoque: {produto['quantidade_estoq']}")


