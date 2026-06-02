matriz = [
    [1, 2, 3],
    [4, 2, 6],
    [7, 8, 2]
]

elemento = int(input("Digite o número que deseja procurar: "))

contador = 0

for linha in matriz:
    for numero in linha:
        if numero == elemento:
            contador += 1

print("O elemento apareceu", contador, "vezes.")