quantidade_turmas = int(input("Digite a quantidade de turmas: "))

total_alunos = 0

for contador in range(1, quantidade_turmas + 1):
    alunos = int(input("Digite a quantidade de alunos da turma: "))

    while alunos > 40:
        print("Uma turma não pode ter mais de 40 alunos.")
        alunos = int(input("Digite novamente a quantidade de alunos da turma: "))

    total_alunos = total_alunos + alunos

media = total_alunos / quantidade_turmas

print("O número médio de alunos por turma é:", media)