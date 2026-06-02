n = int(input("Digite a quantidade de termos: "))

soma = 0
denominador = 1

for numerador in range(1, n + 1):
    soma += numerador / denominador
    print(numerador, "/", denominador)

    denominador += 2

print("Soma:", soma)