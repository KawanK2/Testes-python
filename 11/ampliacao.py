from faker import Faker
import random
import sys
import math

print(sys.executable)
print (sys.path)

fake = Faker('pt_BR')
agenda_ficticia = []
dic = {'nome':'',
       'endereço':'',
       'email':'',
       'notas':'',
       'média geométrica':''
        }

for registro in range(10):
    dic.update({'nome': fake.name()})
    dic.update({'endereço': fake.address()})
    dic.update({'email': fake.email})
    x = random.uniform(0, 10)
    y = random.uniform(0, 10)
    if (x and y > 0):
        media = math.sqrt(x * y)
        dic.update({'notas':(x, y)})
        dic.update({'média geométrica': media})
    agenda_ficticia.append([dic])
