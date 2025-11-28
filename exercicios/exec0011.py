from random import randint as r

numeros = (r(1, 100), r(1, 100), r(1, 100), r(1, 100), r(1, 100))

maior = menor = n = numeros[0]

for n in numeros :
    if n > maior :
        maior = n
    elif n < menor :
            menor = n

print(f"O maior número na tupla {numeros} é: {maior}")
print(f"O menor número na tupla {numeros} é: {menor}")