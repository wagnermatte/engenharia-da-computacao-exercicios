nota = int(input("Digite sua nota (0-10): "))

while nota < 0 or nota > 10:
    print("Valor inválido! Digite somente números que sejam entra 0 e 10.")
    nota = int(input("Digite sua nota novamente: "))

print("Sua nota é:", nota)
