n = int(input("Digite um número inteiro: "))

print("Números primos entre 1 e", n)

for numero in range(1, n + 1):
    divisores = 0

    for contador in range(1, numero + 1):
        if numero % contador == 0:
            divisores = divisores + 1

    if divisores == 2:
        print(numero)