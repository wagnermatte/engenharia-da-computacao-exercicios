nome = input("Informe seu nome: ")
senha = input("Informe sua senha: ")

while senha == nome or senha in nome:
    print("Sua senha não pode conter seu nome")
    senha = input("Informe uma senha válida: ")
else:
    print("Cadastro realizado com sucesso!")