# Exemplo 04 Cadastrando vendas e verificando se atingiram a meta
# cria uma lista vazia
vendas =[]

# preciso pegar 5 valores para preencher minha lista
for i in range(5): 
    valor = float(input("Digite o valor da venda: "))
    vendas.append(valor) # adiciona o valor digitado pelo usuario a lista
print("Vendas cadastradas: ", vendas) # exibe as vendas cadastradas

# verificando quais valores da lista sao maiores do que 300
for num in vendas: 
    if num >=300: # verifica se o valor é maior ou igual a 300
        print(f"Venda acima da meta: R$ {num:.2f}")
    else: # Caso contrário
        print(f"Venda abaixo da meta: R$ {num:.2f}")