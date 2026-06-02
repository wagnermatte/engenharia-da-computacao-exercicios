n = int(input("Digite a quantidade de termos da sequência: "))

primeiro = 1
segundo = 1

if n <= 0:
    print("Quantidade inválida.")
elif n == 1:
    print(primeiro)
else:
    print(primeiro)
    print(segundo)

    for contador in range(3, n + 1):
        proximo = primeiro + segundo
        print(proximo)

        primeiro = segundo
        segundo = proximo