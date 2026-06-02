cont_0_25 = 0
cont_26_50 = 0
cont_51_75 = 0
cont_76_100 = 0

numero = int(input("Digite um número: "))

while numero >= 0:
    if numero <= 25:
        cont_0_25 += 1
    elif numero <= 50:
        cont_26_50 += 1
    elif numero <= 75:
        cont_51_75 += 1
    elif numero <= 100:
        cont_76_100 += 1

    numero = int(input("Digite um número: "))

print("[0-25]:", cont_0_25)
print("[26-50]:", cont_26_50)
print("[51-75]:", cont_51_75)
print("[76-100]:", cont_76_100)