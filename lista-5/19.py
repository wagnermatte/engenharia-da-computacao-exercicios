texto = input("Digite uma palavra ou frase: ").lower()

vogais = 0
consoantes = 0

for letra in texto:
    if letra in "aeiou":
        vogais += 1
    elif letra >= "a" and letra <= "z":
        consoantes += 1

print("Vogais:", vogais)
print("Consoantes:", consoantes)