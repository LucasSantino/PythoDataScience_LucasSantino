# Aula 03 - Exemplo estrutura de repetição for

# inicializa a variavel soma com o valor 0
soma =0

for i in range(5):
    # Solicita ao usuario que digite a temperatura
    temperatura = float(input(f'Temperatura {i+1}: '))
    soma += temperatura 
    # soma = soma + temperatura
# calcula a media das temperaturas
media = soma /5
# exibe a media da temperatura com duas casas decimais
print(f'Temperatura média: {media:.2f} ºC')
