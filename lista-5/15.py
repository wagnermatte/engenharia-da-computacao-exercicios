matriz = [
    [10, 20, 30],
    [5, 15, 25],
    [40, 2, 8]
]

maior = matriz[0][0]
menor = matriz[0][0]

for linha in matriz:
    for numero in linha:
        if numero > maior:
            maior = numero

        if numero < menor:
            menor = numero

print("Maior número:", maior)
print("Menor número:", menor)