numero = int(input("Montar a tabuada de: "))
inicio = int(input("Começar por: "))
fim = int(input("Terminar em: "))

while fim < inicio:
    print("O final não pode ser menor que o inicial.")
    inicio = int(input("Começar por: "))
    fim = int(input("Terminar em: "))

print("Vou montar a tabuada de", numero, "começando em", inicio, "e terminando em", fim)

for contador in range(inicio, fim + 1):
    resultado = numero * contador
    print(numero, "X", contador, "=", resultado)