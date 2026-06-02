voto1 = 0
voto2 = 0
voto3 = 0
voto4 = 0
nulo = 0
branco = 0
total = 0

voto = int(input("Digite o voto: "))

while voto != 0:
    if voto == 1:
        voto1 += 1
    elif voto == 2:
        voto2 += 1
    elif voto == 3:
        voto3 += 1
    elif voto == 4:
        voto4 += 1
    elif voto == 5:
        nulo += 1
    elif voto == 6:
        branco += 1
    else:
        print("Voto inválido")

    total += 1
    voto = int(input("Digite o voto: "))

print("Candidato 1:", voto1)
print("Candidato 2:", voto2)
print("Candidato 3:", voto3)
print("Candidato 4:", voto4)
print("Nulos:", nulo)
print("Brancos:", branco)

if total > 0:
    print("Percentual nulos:", nulo * 100 / total, "%")
    print("Percentual brancos:", branco * 100 / total, "%")