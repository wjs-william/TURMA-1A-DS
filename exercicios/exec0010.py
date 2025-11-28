import random

l = []

for i in range(5):
    l.append(random.randint(1, 100))

numeros = tuple(l)
maior = menor = n = numeros[0]

for n in numeros :
    if n > maior :
        maior = n
    elif n < menor :
            menor = n

print(f"O maior número na tupla {numeros} é: {maior}")
print(f"O menor número na tupla {numeros} é: {menor}")