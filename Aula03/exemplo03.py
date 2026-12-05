 # Ex Listas verificando o valor máximo e minimo
# cria a lista vendas
vendas = [150,280,350,120,500]

# calculando o total da soma dos elementos da lista
total = sum(vendas)
quantidade = len(vendas) # calcula a quantidade de elementos da lista
media = total /quantidade # Calcula a media
maior = max(vendas) # pega o maior valor
menor = min(vendas) # pega o menor valor da lista
print(f'Total: R$ {total:.2f}') # Exibe o total de vendas com duas casas decimais
print(f'Quantidade: {quantidade}') # exibe a quantidade de elementos da lista no terminal
print(f'Média: {media:.2f}') # exibe a media
print(f'Maior venda: R$ {maior:.2f}')
print(f'Menor venda: R$ {menor:.2f}')
vendas.append(300)
print(vendas)
print(len(vendas))
