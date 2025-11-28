"""
Desenvolva um algoritmo que leia duas notas de um aluno, calcule
e mostre a sua média 
"""
nota1 = float (input ("Entre com a primeira nota: "))
nota2 = float (input ("Entre com a segunda nota: "))

soma = (nota1 + nota2)
media = (soma/2)

print(f"A média das suas notas é: {media}")

if (media >= 6.0) :
    print("Aprovado")
elif (media >= 4.0 and media < 6.0) :
    print("Recuperação")
else :
    print("Reprovado")

