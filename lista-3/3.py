nome = input("Digite seu nome: ")
while len(nome) < 3:
    print("Seu nome não pode conter menos que 3 caracteres")
    nome = input("Informe seu nome novamente: ")

idade = int(input("Digite sua idade: "))
while idade < 0 or idade > 150:
    print("Sua idade deve ser entre 0 e 150, e digite apenas números.")
    idade = int(input("Informe sua idade novamente: "))

salario = float(input("Digite seu salario: "))
while salario < 0:
    print("Seu salário deve ser maior que zero.")
    salario = float(input("Informe seu salário novamente: "))

sexo = input("Digite seu sexo ('m' ou 'f'): ").lower()
while sexo != "f" and sexo != "m":
    print("Informação inválida! Digite 'm' ou 'f'")
    sexo = input("Informe o sexo novamente ('m' ou 'f'): ").lower()

estadoCivil = input("Digite seu Estado Cicil ('s', 'c', 'v', 'd'): ").lower()
while estadoCivil != "s" and estadoCivil != "c" and estadoCivil != "v" and estadoCivil != "d":
    print("Informação inválida! Digite: 's'; 'c'; 'v'; 'd'")
    estadoCivil = input("Informe o sexo novamente ('s', 'c', 'v', 'd'): ")
