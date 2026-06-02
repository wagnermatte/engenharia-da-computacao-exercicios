populacao_a = 80000
populacao_b = 200000

taxa_a = 0.03
taxa_b = 0.015

anos = 0

while populacao_a < populacao_b:
    populacao_a += populacao_a * taxa_a
    populacao_b += populacao_b * taxa_b
    anos += 1

print("Serão necessários", anos, "anos.")
print("População A:", int(populacao_a))
print("População B:", int(populacao_b))