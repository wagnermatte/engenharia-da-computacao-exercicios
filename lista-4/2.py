numero = int(input("Digite um número inteiro: "))

divisores = 0

print("Números que dividem", numero, ":")

for contador in range(1, numero + 1):
    if numero % contador == 0:
        print(contador)
        divisores = divisores + 1

if divisores == 2:
    print("O número", numero, "é primo.")
else:
    print("O número", numero, "não é primo.")