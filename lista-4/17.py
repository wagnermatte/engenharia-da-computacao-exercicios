codigo = int(input("Digite o código do cliente ou 0 para sair: "))

quantidade = 0
soma_alturas = 0
soma_pesos = 0

while codigo != 0:
    altura = float(input("Digite a altura do cliente: "))
    peso = float(input("Digite o peso do cliente: "))

    if quantidade == 0:
        codigo_mais_alto = codigo
        mais_alto = altura

        codigo_mais_baixo = codigo
        mais_baixo = altura

        codigo_mais_gordo = codigo
        mais_gordo = peso

        codigo_mais_magro = codigo
        mais_magro = peso
    else:
        if altura > mais_alto:
            mais_alto = altura
            codigo_mais_alto = codigo

        if altura < mais_baixo:
            mais_baixo = altura
            codigo_mais_baixo = codigo

        if peso > mais_gordo:
            mais_gordo = peso
            codigo_mais_gordo = codigo

        if peso < mais_magro:
            mais_magro = peso
            codigo_mais_magro = codigo

    soma_alturas = soma_alturas + altura
    soma_pesos = soma_pesos + peso
    quantidade = quantidade + 1

    codigo = int(input("Digite o código do cliente ou 0 para sair: "))

if quantidade > 0:
    media_alturas = soma_alturas / quantidade
    media_pesos = soma_pesos / quantidade

    print("Cliente mais alto:", codigo_mais_alto, "-", mais_alto)
    print("Cliente mais baixo:", codigo_mais_baixo, "-", mais_baixo)
    print("Cliente mais gordo:", codigo_mais_gordo, "-", mais_gordo)
    print("Cliente mais magro:", codigo_mais_magro, "-", mais_magro)
    print("Média das alturas:", media_alturas)
    print("Média dos pesos:", media_pesos)
else:
    print("Nenhum cliente foi cadastrado.")