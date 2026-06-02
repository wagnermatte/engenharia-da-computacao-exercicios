divida = float(input("Digite o valor da dívida: R$ "))

parcelas = [1, 3, 6, 9, 12]
juros = [0, 10, 15, 20, 25]

for i in range(5):
    valor_juros = divida * juros[i] / 100
    valor_total = divida + valor_juros
    valor_parcela = valor_total / parcelas[i]

    print("Dívida: R$", valor_total)
    print("Juros: R$", valor_juros)
    print("Parcelas:", parcelas[i])
    print("Valor da parcela: R$", valor_parcela)
    print()