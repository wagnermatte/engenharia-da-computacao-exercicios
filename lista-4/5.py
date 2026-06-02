quantidade = int(input("Quantas pessoas existem na turma? "))

soma_idades = 0

for contador in range(1, quantidade + 1):
    idade = int(input("Digite a idade da pessoa: "))
    soma_idades = soma_idades + idade

media = soma_idades / quantidade

print("Média de idade:", media)

if media >= 0 and media <= 25:
    print("A turma é jovem.")
elif media >= 26 and media <= 60:
    print("A turma é adulta.")
else:
    print("A turma é idosa.")