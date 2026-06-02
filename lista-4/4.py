quantidade = int(input("Quantas notas serão digitadas? "))

soma = 0

for contador in range(1, quantidade + 1):
    nota = float(input("Digite a nota: "))
    soma = soma + nota

media = soma / quantidade

print("A média das notas é:", media)