import fat

n = int(input('Digite um Número: '))
if (n < 0): 
    print('Número deve ser positivo')
else:
    print(f'O fatorial de {n} é {fat.fat(n)}')

