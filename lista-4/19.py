for contador in range(1, 11):
    numero_aluno = int(input("Digite o número do aluno: "))
    altura = int(input("Digite a altura do aluno em centímetros: "))

    if contador == 1:
        aluno_mais_alto = numero_aluno
        maior_altura = altura

        aluno_mais_baixo = numero_aluno
        menor_altura = altura
    else:
        if altura > maior_altura:
            maior_altura = altura
            aluno_mais_alto = numero_aluno

        if altura < menor_altura:
            menor_altura = altura
            aluno_mais_baixo = numero_aluno

print("Aluno mais alto:", aluno_mais_alto)
print("Altura:", maior_altura, "cm")

print("Aluno mais baixo:", aluno_mais_baixo)
print("Altura:", menor_altura, "cm")