gabarito = ["A", "B", "C", "D", "E", "E", "D", "C", "B", "A"]

maior = 0
menor = 10
total_alunos = 0
soma = 0

continuar = "s"

while continuar == "s":
    acertos = 0

    for i in range(10):
        resposta = input("Resposta da questão: ").upper()

        if resposta == gabarito[i]:
            acertos += 1

    print("Acertos:", acertos)

    if acertos > maior:
        maior = acertos

    if acertos < menor:
        menor = acertos

    soma += acertos
    total_alunos += 1

    continuar = input("Outro aluno? s/n: ")

media = soma / total_alunos

print("Maior acerto:", maior)
print("Menor acerto:", menor)
print("Total de alunos:", total_alunos)
print("Média da turma:", media)