numero = int(input("Digite um número entre 1 e 10: "))

while numero < 1 or numero > 10:
    print("Número inválido.")
    numero = int(input("Digite um número entre 1 e 10: "))

print("Tabuada de", numero)

for contador in range(1, 11):
    resultado = numero * contador
    print(numero, "X", contador, "=", resultado)