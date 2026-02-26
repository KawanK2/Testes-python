print('Verificação de idade para CNH\n')
diahj = 30
meshj = 8
anohj = 2025

ano = int(input('Em que ano você nasceu? '))
mes = int(input('Em que mês você nasceu? (ex: jan = 1.fev = 2.) '))
dia = int(input('Em que dia você nasceu? '))

if (ano > anohj or ano < 1925):
    print('\nData impossível. Tente novamente')
elif (dia > 31 or dia < 1):
    print('\nData impossível. Tente novamente')
elif (mes > 12 or mes < 1):
    print('\nData impossível. Tente novamente')
elif (ano == 2007):
    if (mes > meshj):
        print ('\nVocê não possui idade suficiente para fazer a CNH')
    elif (mes == meshj):
            if (dia > diahj):
                print ('\nVocê não possui idade suficiente para fazer a CNH')
    elif (mes < meshj):
        print ('\nVocê possui idade suficiente para fazer a CNH')
elif (ano > 2007):
    print ('\nVocê não possui idade suficiente para fazer a CNH')
else:
    print ('\nVocê possui idade suficiente para fazer a CNH \nParabéns!!!')