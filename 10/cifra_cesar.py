def criptografar_cesar(texto, chave):
    texto_criptografado = ""
    for char in texto:
        if ('a' <= char <= 'z'):
            start = ord('a')
        elif ('A' <= char <= 'Z'):
            start = ord('A')
        else:
            texto_criptografado += char
            continue
        nova_posicao = (ord(char) - start + chave) % 26 + start
        texto_criptografado += chr(nova_posicao)
    return texto_criptografado

def descriptografar_cesar(texto, chave):
    texto_descriptografado = ""
    for char in texto:
        if ('a' <= char <= 'z'):
            start = ord('a')
        elif ('A' <= char <= 'Z'):
            start = ord('A')
        else:
            texto_descriptografado += char
            continue
        nova_posicao = (ord(char) - start - chave + 26) % 26 + start
        texto_descriptografado += chr(nova_posicao)
    return texto_descriptografado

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
        print('4 - Criptografar arquivo')
        print('5 - Descriptografar arquivo' )
        print('6 - Fechar programa')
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
        nome = str(input('\n Digite o nome do arquivo: '))
        chave = int(input('Digite a chave de acesso da criptografia: '))
        nome = nome + '.txt'
        arquivo = open(nome,'r')
        texto = arquivo.read()
        text_cript = criptografar_cesar(texto, chave)
        arquivo = open(nome,'w')
        arquivo.write(text_cript)
    elif (op == 5):
        nome = str(input('\n Digite o nome do arquivo: '))
        chave = int(input('Digite a chave de acesso: '))
        nome = nome + '.txt'
        arquivo = open(nome,'r')
        texto = arquivo.read()
        text_cript = descriptografar_cesar(texto, chave)
        arquivo = open(nome,'w')
        arquivo.write(text_cript)
    elif (op == 6):
        break
    else:
        print('Operação não encontrada')
        continue