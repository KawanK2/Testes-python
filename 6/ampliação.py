#C(n,k)=n!/k!(n−k)!
def fat(n):
    if (n == 0):
        return 1
    else:
        f = 1
        for i in range(1, n + 1):
            f *= i
        return f
print('Cosiderando a fórmula abaixo:\nC(n,k)=n!/k!(n−k)!')
n = int(input('\ndigite um número(n): '))
k = int(input('digite outro número(k): '))
if (n > 0 and k > 0 and n >= k):      
    sub = n - k
    total = fat(n) / (fat(k) * fat(sub))
    print(f'Combinação de {n} e {k} é {total}')
elif (n < 0 or k < 0):
    print('Os dois números devem ser positivos')
else:
    print('n deve ser maior ou igual a k')


