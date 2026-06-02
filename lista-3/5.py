populacao_a = int(input("Digite a população da cidade A: "))
populacao_b = int(input("Digite a população da cidade B: "))

taxa_a = float(input("Digite a taxa de crescimento população da cidade A: "))
taxa_b = float(input("Digite a taxa de crescimento população da cidade B: "))

anos = 0

while populacao_a < populacao_b:
    populacao_a += populacao_a * taxa_a
    populacao_b += populacao_b * taxa_b
    anos += 1

print("Serão necessários", anos, "anos.")
print("População A:", int(populacao_a))
print("População B:", int(populacao_b))