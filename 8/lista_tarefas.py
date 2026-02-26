print('SUA LISTA DE TAREFAS')
tarefa = str(input('Adicione sua primeira tarefa: '))
lista = list([tarefa])  

while True:
    print('\n1 - Adicionar uma tarefa')
    print('2 - Ver todas as tarefas')
    print('3 - Remover uma tarefa')
    print('4 - Sair do sistema\n')
    op = float(input('Escolha uma das opções acima: '))
    if (op == 1):
        tarefa = str(input('Digite a tarefa: '))
        lista.append(tarefa)
    elif (op == 2):
        print(lista)
    elif (op == 3):
        tarefa = str(input('digite o item concluído: '))
        if (lista.count(tarefa) == 0):
            print('Essa tarefa não está na lista!!!')
            continue
        else:
            lista.remove(tarefa)
    elif (op == 4):
        break
    else:
        print('Essa operação não existe.')
        continue