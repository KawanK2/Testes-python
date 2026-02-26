def tr(frase, palavra):
    frase = frase.lower()
    palavra = palavra.lower()
    find = 0
    contador = 0
    while True:
        find = frase.find(palavra, find)
        if (find == -1):
            break
        contador += 1
        find += 1
    return contador

frase = str(input('Digite uma frase: '))
palavra = str(input('Digite uma palavra: '))
print(tr(frase, palavra))