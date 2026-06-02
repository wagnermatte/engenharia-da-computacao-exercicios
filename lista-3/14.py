pares = 0
impares = 0

for contador in range(1, 11):
    numero = int(input("Digite um número inteiro: "))

    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Quantidade de números pares:", pares)
print("Quantidade de números ímpares:", impares)