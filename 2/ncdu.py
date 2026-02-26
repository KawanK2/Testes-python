num = int(input('Digite um número inteiro com até três digitos: '))
unidade = num % 10
dezena = num // 10 % 10 * 10
centena = num // 10 // 10 % 10 * 100
soma = centena + dezena + unidade 

print('Centena: ', centena, 'Dezena: ', dezena, 'Unidade: ', unidade,   sep=' - ')
print(f'\n{centena} + {dezena} + {unidade} =', soma)
