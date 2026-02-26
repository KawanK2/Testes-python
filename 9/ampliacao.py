contatos = {'0':'0'}
def criaagenda(contatos):
    print('Adicione o primeiro item')
    nome = str(input('Digite o nome do contato: '))
    endereco = str(input('Digite o endereço do contato: '))
    telefone = int(input('Digite um telefone celular: '))
    contatos = {nome:{endereco:telefone}}
    return contatos
def criaitem(contatos):
    nome = str(input('Digite o nome do contato: '))
    endereco = str(input('Digite o endereço do contato: '))
    telefone = int(input('Digite um telefone celular: '))
    return contatos.update({nome:{endereco:telefone}})
def removeitem(contatos):
    nome = str(input('Digite o nome a ser deletado: '))
    valor = contatos.get(nome)
    if (valor == None):
        return 'Não localizado'
    else:
        item = contatos.pop(nome)
        return 'item deletado'
def mostraitems(contatos):
    nome = str(input('Digite um nome na agenda: '))
    valor = contatos.get(nome)
    if (valor == None):
        return 'Não localizado'
    else:
        return valor

while True:
    print('\nEscolha uma das opções abaixo')
    print('1 - Crir agenda')
    print('2 - Mostrar item')
    print('3 - Criar item')
    print('4 - Remover item')
    print('5 - Mostrar todos os itens')
    print('6 - Sair do sistema\n')
    op = float(input(': '))
    if (op == 1):
        contatos = criaagenda(contatos)
        print(contatos)
    elif (op == 2):
        print(mostraitems(contatos))
    elif (op == 3):
        print(criaitem(contatos))
    elif (op == 4):
        print(removeitem(contatos))
    elif (op == 5):
        print(contatos)
    elif(op == 6):
        break
    else:
        print('Operação não encontrada')
        continue
