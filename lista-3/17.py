numero = int(input("Digite um número inteiro: "))

fatorial = 1

for contador in range(numero, 0, -1):
    fatorial = fatorial * contador

print("O fatorial de", numero, "é:", fatorial)