continuar = "s"

while continuar == "s":
    numero = int(input("Digite um número inteiro positivo menor que 16: "))

    while numero < 0 or numero >= 16:
        print("Número inválido.")
        numero = int(input("Digite um número inteiro positivo menor que 16: "))

    fatorial = 1

    for contador in range(numero, 0, -1):
        fatorial = fatorial * contador

    print("O fatorial de", numero, "é:", fatorial)

    continuar = input("Deseja calcular outro fatorial? (s/n): ").lower()