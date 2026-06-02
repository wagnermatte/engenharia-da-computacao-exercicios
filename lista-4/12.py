numero = int(input("Fatorial de: "))

fatorial = 1

print(str(numero) + "! = ", end="")

for contador in range(numero, 0, -1):
    fatorial = fatorial * contador

    if contador > 1:
        print(contador, ". ", end="")
    else:
        print(contador, "= ", end="")

print(fatorial)