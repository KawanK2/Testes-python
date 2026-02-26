def criar(nome):
    arquivo = open(nome, 'x')
    return 'Arquivo criado' and nome
def acessar(nome):
        arquivo = open(nome,'r')
        for linha in arquivo:
            return linha
def inserir(nome):
        arquivo = open(nome,'a')
        valor = str(input('Digite a modificação: '))
        valor = valor + '\n'
        arquivo.write(valor)
        return 'Linha adicionada'
def menu(op):
    if (op == 1):
        print('\nEscolha uma das opções abaixo')
        print('1 - Criar arquivo de texto')
        print('2 - Ler arquivo de texto')
        print('3 - Inserir conteúdo')
        print('4 - Encerrar programa')
    elif(op == 0):
        pass
    else:
        print('Operação não encontrada')
    
while True:
    arquivo = None
    op = int(input('\ndeseja ver o menu? (sim = 1) (não = 0)'))
    menu(op)
    op = int(input('\nQual será a operação?'))
    if (op == 1):
        nome = str(input('\n Digite o nome do arquivo: '))
        nome = nome + '.txt'
        print(criar(nome))
    elif (op == 2):
        nome = str(input('\n Digite o nome do arquivo: '))
        nome = nome + '.txt'
        print(acessar(nome))
    elif (op == 3):
        nome = str(input('\n Digite o nome do arquivo: '))
        nome = nome + '.txt'
        print(inserir(nome))
    elif (op == 4):
        break
    else:
        print('Operação não encontrada')
        continue