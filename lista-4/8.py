quantidade_cds = int(input("Digite a quantidade de CDs: "))

valor_total = 0

for contador in range(1, quantidade_cds + 1):
    valor = float(input("Digite o valor do CD: R$ "))
    valor_total = valor_total + valor

valor_medio = valor_total / quantidade_cds

print("Valor total investido: R$", valor_total)
print("Valor médio por CD: R$", valor_medio)