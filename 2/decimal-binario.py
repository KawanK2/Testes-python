print('Conversor de Número decimal para binario')
decimal = int(input('Digite um número entre 0 e 15: '))
n4 = decimal % 2
bin = decimal // 2
n3 = bin % 2
bin = bin // 2 
n2 = bin % 2
bin = bin // 2
n1 = bin % 2

print(n1, n2, n3, n4)