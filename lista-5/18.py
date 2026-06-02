matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

nova_matriz = []

for i in range(len(matriz) - 1, -1, -1):
    nova_matriz.append(matriz[i])

print(nova_matriz)