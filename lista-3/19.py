quantidade = int(input("Quantos números você deseja digitar? "))

numero = int(input("Digite um número entre 0 e 1000: "))

while numero < 0 or numero > 1000:
    print("Número inválido.")
    numero = int(input("Digite um número entre 0 e 1000: "))

maior = numero
menor = numero
soma = numero

for contador in range(1, quantidade):
    numero = int(input("Digite um número entre 0 e 1000: "))

    while numero < 0 or numero > 1000:
        print("Número inválido.")
        numero = int(input("Digite um número entre 0 e 1000: "))

    if numero > maior:
        maior = numero

    if numero < menor:
        menor = numero

    soma = soma + numero

print("Menor valor:", menor)
print("Maior valor:", maior)
print("Soma dos valores:", soma)