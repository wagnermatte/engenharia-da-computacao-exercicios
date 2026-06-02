continuar = "s"

while continuar == "s":
    print("Lojas Tabajara")

    total = 0
    contador = 1

    preco = float(input("Produto " + str(contador) + ": R$ "))

    while preco != 0:
        total = total + preco
        contador = contador + 1
        preco = float(input("Produto " + str(contador) + ": R$ "))

    print("Total: R$", round(total, 2))

    dinheiro = float(input("Dinheiro: R$ "))
    troco = dinheiro - total

    print("Troco: R$", round(troco, 2))

    continuar = input("Deseja registrar outra compra? (s/n): ").lower()