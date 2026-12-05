# Exemplo 11 Exibindo os elementos do dicionario com for
produto = {
    "codigo":101,
    "nome":"Notebook",
    "preco": 3500.00,
    "estoque":10
}

for chave,valor in produto.items():
    print(f"{chave}: {valor}")