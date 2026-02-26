print('Consumo médio do seu veículo!!!\n')
distancia = float(input('Qual foi a distância percorrida? (Km) '))
combustivel = float(input('Qual foi a quantidade de combustível consumida? (L) '))
total = distancia / combustivel
print(f'Seu consumo foi: {total:.2f}')
