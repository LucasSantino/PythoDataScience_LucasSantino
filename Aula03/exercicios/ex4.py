'''
Ex 4)  A empresa possui cinco categorias fixas de produtos:
● Sensores.
● Motores elétricos.
● Controladores industriais.
● Inversores de frequência.
● Equipamentos de automação

Desenvolva um programa que permita:
● Armazenar as categorias em uma tupla.
● Exibir todas as categorias disponíveis.
● Solicitar ao usuário o índice de uma categoria.
● Verificar se o índice informado é válido.
● Exibir a categoria seleciona
'''


categorias = (
    "Sensores",
    "Motores elétricos",
    "Controladores industriais",
    "Inversores de frequência",
    "Equipamentos de automação"
)

print("\nCategorias disponiveis:-")

for i in range(len(categorias)):
    print(f"{i} - {categorias[i]}")

indice = int(input("\nDigite o índice da categoria desejada: "))

if indice >= 0 and indice < len(categorias):
    print(f"\nCategoria selecionada: {categorias[indice]}")
else:
    print("\nÍndice inválido! Escolha uma categoria disponível.")

