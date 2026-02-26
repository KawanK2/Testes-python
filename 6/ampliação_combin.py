#C(n,k)=n!/k!(n−k)!
import fat

print('Cosiderando a fórmula abaixo:\nC(n,k)=n!/k!(n−k)!')
n = int(input('\ndigite um número(n): '))
k = int(input('digite outro número(k): '))
if (n > 0 and k > 0 and n >= k):      
    sub = n - k
    total = fat.fat(n) / fat.fat(k) * fat.fat(sub)
    print(f'Combinação de {n} e {k} é {total}')
elif (n < 0 or k < 0):
    print('Os dois números devem ser positivos')
else:
    print('n deve ser maior ou igual a k')


