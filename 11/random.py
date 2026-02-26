from faker import Faker
import random

fake = Faker('pt_BR')

print(fake.name())
print(fake.address())
print(fake.email())
cont = 0
while (cont != 2):
    num = random.uniform(0, 10)
    print(f'{num:.2f}')
    cont += 1
