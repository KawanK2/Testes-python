print('Digite qualquer número \n')
contador = 0
n2 = int
n3 = int
n4 = int
n5 = int

while (contador < 5):
    n = int(input('digite um número: '))
    val = n % 2
    if (val == 0):
        if (contador == 0):
            n1 = n
        elif (contador == 1):
            n2 = n
        elif (contador == 2):
            n3 = n
        elif (contador == 3):
            n4 = n
        elif (contador == 4):
            n5 = n
        contador += 1
print(n1, n2, n3, n4, n5, 'Foram os números pares digitados')

