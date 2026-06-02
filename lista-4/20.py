soma_veiculos = 0
soma_acidentes_menos_2000 = 0
quantidade_cidades_menos_2000 = 0

for contador in range(1, 6):
    codigo = int(input("Digite o código da cidade: "))
    veiculos = int(input("Digite o número de veículos de passeio: "))
    acidentes = int(input("Digite o número de acidentes com vítimas: "))

    indice = acidentes

    if contador == 1:
        maior_indice = indice
        cidade_maior_indice = codigo

        menor_indice = indice
        cidade_menor_indice = codigo
    else:
        if indice > maior_indice:
            maior_indice = indice
            cidade_maior_indice = codigo

        if indice < menor_indice:
            menor_indice = indice
            cidade_menor_indice = codigo

    soma_veiculos = soma_veiculos + veiculos

    if veiculos < 2000:
        soma_acidentes_menos_2000 = soma_acidentes_menos_2000 + acidentes
        quantidade_cidades_menos_2000 = quantidade_cidades_menos_2000 + 1

media_veiculos = soma_veiculos / 5

print("Maior índice de acidentes:", maior_indice)
print("Cidade com maior índice:", cidade_maior_indice)

print("Menor índice de acidentes:", menor_indice)
print("Cidade com menor índice:", cidade_menor_indice)

print("Média de veículos nas cinco cidades:", media_veiculos)

if quantidade_cidades_menos_2000 > 0:
    media_acidentes = soma_acidentes_menos_2000 / quantidade_cidades_menos_2000
    print("Média de acidentes nas cidades com menos de 2000 veículos:", media_acidentes)
else:
    print("Nenhuma cidade possui menos de 2000 veículos.")