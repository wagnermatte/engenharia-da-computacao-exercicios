eleitores = int(input("Digite o número total de eleitores: "))

votos_candidato_1 = 0
votos_candidato_2 = 0
votos_candidato_3 = 0

for contador in range(1, eleitores + 1):
    print("Candidatos:")
    print("1 - Candidato 1")
    print("2 - Candidato 2")
    print("3 - Candidato 3")

    voto = int(input("Digite o número do candidato: "))

    if voto == 1:
        votos_candidato_1 = votos_candidato_1 + 1
    elif voto == 2:
        votos_candidato_2 = votos_candidato_2 + 1
    elif voto == 3:
        votos_candidato_3 = votos_candidato_3 + 1
    else:
        print("Voto inválido.")

print("Votos do candidato 1:", votos_candidato_1)
print("Votos do candidato 2:", votos_candidato_2)
print("Votos do candidato 3:", votos_candidato_3)