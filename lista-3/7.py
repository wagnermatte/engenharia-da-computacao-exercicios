numero = float(input("Digite um número: "))
maior = numero

for contador in range(4):
    numero = float(input("Digite um número: "))

    if numero > maior:
        maior = numero

print("O maior número é:", maior)