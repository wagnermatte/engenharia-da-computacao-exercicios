matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

linhas = len(matriz)
colunas = len(matriz[0])

todas_iguais = True

for linha in matriz:
    if len(linha) != colunas:
        todas_iguais = False

quadrada = linhas == colunas and todas_iguais

print(quadrada)