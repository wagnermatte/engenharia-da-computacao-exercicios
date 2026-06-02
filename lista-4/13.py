quantidade = 0
soma = 0

temperatura = float(input("Digite uma temperatura ou 999 para parar: "))

maior = temperatura
menor = temperatura

while temperatura != 999:
    quantidade = quantidade + 1
    soma = soma + temperatura

    if temperatura > maior:
        maior = temperatura

    if temperatura < menor:
        menor = temperatura

    temperatura = float(input("Digite uma temperatura ou 999 para parar: "))

if quantidade > 0:
    media = soma / quantidade

    print("Menor temperatura:", menor)
    print("Maior temperatura:", maior)
    print("Média das temperaturas:", media)
else:
    print("Nenhuma temperatura foi informada.")