# Exemplo 1 - lista

vendas = [150.00, 280.00, 350.00,120.00,500.00]
print(vendas)
print(len(vendas)) # verifica o tamanho da lista
print(vendas[4])
vendas.append(700) # adiciona um elemento ao final da lista
print(vendas)
vendas.pop(2) #remove o elemento da posição 2 da lista
print(vendas)
vendas[3]= 720.00
print(vendas)
vendas.insert(3,875) # adiciona na posição 3 o elemento 875
print(vendas)
vendas.remove(875) # remove - função para remover o valor da lista
vendas.pop(2) # pop função remove pelo indice o elemento da lista 
print(vendas)
vendas.sort() # ordena em ordem crescente
print(vendas)
vendas.reverse()
print(vendas)