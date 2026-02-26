print('Verificador de Número Primo\n')
num = int(input('Digite um número: '))

for l in range(2, num):
    if (num % l == 0):
        vl = False
        break
    else:
        vl = True

if (num == 1):
    vl = False
elif (num == 2):
    vl = True

if (vl == True):
    print(num, 'É um número primo')
else:
    print(num, 'Não é um número primo')