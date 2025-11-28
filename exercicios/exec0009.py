import secrets


nomes = []

for i in range(4) :
    nomes.append(input("Digite o nome de um aluno: "))

escolha = secrets.choice(nomes)

print("O aluno escolhido para limpar o quadro foi: ", escolha)
