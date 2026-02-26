print('DADOS DE VENDAS')
venda = float(input('Adicione o valor da sua primeira venda: '))
lista = list([venda])

while True:
    print('\n1 - Adicionar uma venda')
    print('2 - Calcule a venda total do período')
    print('3 - Buscar o valor mais alto e o mais baixo')
    print('4 - Calcule a média das vendas')
    print('5 - Sair do sistema\n')
    op = float(input('Escolha uma das opções acima: '))
    if (op == 1):
        venda = float(input('\nDigite o valor da venda: '))
        lista.append(venda)
    elif (op == 2):
        soma = sum(lista)
        print(f'\nEsse é seu valor total de vendas: {soma}')
    elif (op == 3):
        alto = max(lista)
        baixo = min(lista)
        print(f'\nEsse é o maior valor: {alto}')
        print(f'\nEsse é o menor valor: {baixo}')
    elif (op == 4):
        media = sum(lista) / len(lista)
        print(media)
    elif (op == 5):
        break
    else:
        print('\nEssa operação não existe.')
        continue