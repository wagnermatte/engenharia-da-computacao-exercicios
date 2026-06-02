numero_1 = int(input("Digite o primeiro número: "))
numero_2 = int(input("Digite o segundo número: "))

if numero_1 < numero_2:
    for numero in range(numero_1 + 1, numero_2):
        print(numero)
else:
    for numero in range(numero_2 + 1, numero_1):
        print(numero)