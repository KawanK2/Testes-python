def palin(frase):
    st_min = frase.lower()
    st_tr = st_min.replace(' ','')
    st_in = st_tr[::-1]
    if (st_in == st_tr):
        return 'Essa frase é um palíndromo!!!'
    else:
        return 'Essa frase não é um palíndromo!!!'
frase = input(str('Digite uma frase: '))
print(palin(frase))
