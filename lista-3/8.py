soma = 0

for contador in range(1, 6):
    numero = float(input("Digite um número: "))
    soma = soma + numero

media = soma / 5

print("A soma dos números é:", soma)
print("A média dos números é:", media)