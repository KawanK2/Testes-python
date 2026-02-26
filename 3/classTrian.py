print('CLASSIFICADOR DE TRIÂNGULOS \n')
l1 = float(input('Digite o valor do primeiro lado do triângulo: '))
l2 = float(input('\nDigite o valor do segundo lado do triângulo: '))
l3 = float(input('\nDigite o valor do Terceiro lado do triângulo: '))

if (l1 + l2 < l3 ):
    print('\nEsses valores não formam um triângulo')
elif (l2 + l3 < l1):
    print('\nEsses valores não formam um triângulo')
elif (l1 + l3 < l2):
    print('\nEsses valores não formam um triângulo')
else:
    if (l1 == l2 == l3):
        print('\nEsse é um triângulo equilátero')
    elif (l1 == l2 or l1 == l3 or l2 == l3):
        print('\nEsse é um triângulo Isósceles')
    elif (l1 != l2 and l1 != l3 and l2 != l3):
        print('\nEsse é um triângulo escaleno')
print('\nAté mais!!!')
