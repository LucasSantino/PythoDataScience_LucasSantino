# Exemplo 08 lista de tuples
vendas =[
    ("Notebook",3500),
    ("Mouse",150),
    ("Monitor",1200),
    ('Teclado',250)

]

# Laço de repetição para percorrer a lista
for produto, valor in vendas:
    print(f'{produto}: R$ {valor:.2f}')
print(vendas)