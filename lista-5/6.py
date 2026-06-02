nome = input("Nome do atleta: ")

while nome != "":
    saltos = []

    for i in range(5):
        salto = float(input("Digite o salto: "))
        saltos.append(salto)

    melhor = max(saltos)
    pior = min(saltos)

    media = (sum(saltos) - melhor - pior) / 3

    print("Melhor salto:", melhor)
    print("Pior salto:", pior)
    print("Média:", media)
    print(nome, ":", media, "m")

    nome = input("Nome do atleta: ")