salario = float(input("Digite o salário inicial: R$ "))

ano_atual = int(input("Digite o ano atual: "))

percentual = 1.5 / 100

for ano in range(1996, ano_atual + 1):
    salario = salario + (salario * percentual)
    percentual = percentual * 2

print("Salário atual: R$", round(salario, 2))