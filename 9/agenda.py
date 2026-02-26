dados = {'Rua Aqui, 0': 11996660000} #passo 1
def ledados(): #passo 2 e 3
    dados.clear()
    endereco = str(input('Digite seu endereço: '))
    telefone = int(input('Digite seu telefone: '))
    dados.update({endereco: telefone})
    return dados
def mostraitems(chave): #passo 6
    valor = agenda.get(chave)
    if (valor == None):
        return 'Não localizado'
    else:
        return valor
print(ledados())
agenda = {'Paulo': dados} # passo 4
print(agenda) #passo 4
print(agenda['Paulo']['casa']) #passo 5
nome = str(input('Digite um nome na agenda: '))
print(mostraitems(nome)) #passo 6