preco_pao = float(input("Preço do pão: R$ "))

print("Panificadora Pão de Ontem - Tabela de preços")

for quantidade in range(1, 51):
    valor = quantidade * preco_pao
    print(quantidade, "- R$", round(valor, 2))