total = 0

codigo = int(input("Digite o código do produto ou 0 para sair: "))

while codigo != 0:
    quantidade = int(input("Digite a quantidade: "))

    if codigo == 100:
        preco = 1.20
    elif codigo == 101:
        preco = 1.30
    elif codigo == 102:
        preco = 1.50
    elif codigo == 103:
        preco = 1.20
    elif codigo == 104:
        preco = 1.30
    elif codigo == 105:
        preco = 1.00
    else:
        preco = 0
        print("Código inválido")

    valor = preco * quantidade
    total += valor

    print("Valor do item: R$", valor)

    codigo = int(input("Digite o código do produto ou 0 para sair: "))

print("Total do pedido: R$", total)