nome = input("Nome do atleta: ")

notas = []

for i in range(7):
    nota = float(input("Digite a nota: "))
    notas.append(nota)

melhor = max(notas)
pior = min(notas)

media = (sum(notas) - melhor - pior) / 5

print("Atleta:", nome)
print("Melhor nota:", melhor)
print("Pior nota:", pior)
print("Média:", media)