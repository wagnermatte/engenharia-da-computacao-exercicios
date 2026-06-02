numero_1 = int(input("Digite o primeiro número: "))
numero_2 = int(input("Digite o segundo número: "))

soma = 0

if numero_1 < numero_2:
    for numero in range(numero_1 + 1, numero_2):
        print(numero)
        soma = soma + numero
else:
    for numero in range(numero_2 + 1, numero_1):
        print(numero)
        soma = soma + numero

print("A soma dos números do intervalo é:", soma)