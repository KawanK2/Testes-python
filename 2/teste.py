a = 1
b = 2.357
print('Usando .format() com índices numéricos\n')
print('Valor de A={0} e B={1} certo?'.format(a, b))
print('Valor de B={1} e A={0} certo?'.format(a, b))
print('Valor de A={1} e B={0} certo?\n'.format(b, a))

print('Formatação de números inteiros (d: decimal)\n:7d - reserva 7 dígitos para o número inteiro\n')
print('Valor de A={0} e B={1} certo?'.format(a, b))
print('Valor de A={0:7d} e B={1} certo?\n'.format(a, b))

print('Alinhamento de números inteiros\n:<7d - alinha à esquerda em 7 dígitos\n:^7d - centraliza em 7 dígitos\n')
print('Valor de A={0:<7d} e B={1} certo?'.format(a, b)) # esquerda
print('Valor de A={0:^7d} e B={1} certo?\n'.format(a, b)) # centralizado

print('Formatação de números de ponto flutuante (f: float)\n:.xf - x casas decimais\n:y.xf - y largura total, x casas decimais\n')
print('Valor de A={0:7d} e B={1:f} certo?'.format(a, b)) # Padrão: 6 casas decimais
print('Valor de A={0:7d} e B={1:.3f} certo?'.format(a, b)) # 3 casas decimais
print('Valor de A={0:7d} e B={1:6.3f} certo?\n'.format(a, b)) # 6 de largura total, 3 casas decimais

print('Demonstração de diferentes larguras e casas decimais para floats\n')
print('valor de A={0:7d} e B={1:1.3f} certo?'.format(a, b))
print('valor de A={0:7d} e B={1:2.3f} certo?'.format(a, b))
print('valor de A={0:7d} e B={1:3.3f} certo?'.format(a, b))
print('valor de A={0:7d} e B={1:4.3f} certo?'.format(a, b))
print('valor de A={0:7d} e B={1:5.3f} certo?'.format(a, b))
print('valor de A={0:7d} e B={1:6.3f} certo?'.format(a, b))
print('valor de A={0:7d} e B={1:7.3f} certo?'.format(a, b))
print('valor de A={0:7d} e B={1:8.3f} certo?\n'.format(a, b))

print('Compatibilidade com printf da linguagem C (usando %)\n')
print('valor de A=%7d e B=%10.4f certo?\n' % (a, b))
print('Usando f-strings (forma moderna e recomendada)\n')
print(f'Valor de A={a} e B={b} certo?')
print(f'Valor de A={a:7d} e B={b:6.3f} certo?\n')