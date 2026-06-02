linhas = int(input("Digite a quantidade de linhas: "))
colunas = int(input("Digite a quantidade de colunas: "))

matriz = []

for i in range(linhas):
    linha = []

    for j in range(colunas):
        linha.append(i * j)

    matriz.append(linha)

print(matriz)