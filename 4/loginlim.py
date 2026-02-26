print('LOGIN\n')
contador = 2
senha_c = 'python123'

while (contador != -1):
    senha_d = input('Digite sua senha: ')
    if (senha_c == senha_d):
        print("Senha correta. Acesso liberado")
        contador = -1
    else:
        print('senha incorreta. Tente Novamente.\n')
        print('Número de tentaivas: ', contador)
        contador -= 1
if (contador == 0):
    print('\nNúmero de tentaivas excedido. Acesso bloqueado')   
        