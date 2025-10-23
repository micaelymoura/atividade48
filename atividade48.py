# Verificação de Senhas Fortes
# Permita que o usuário insira senhas até digitar uma com pelo menos 8 caracteres.
# Quando isso ocorrer, exiba “Senha válida, cadastro permitido.”
senha = (input("Digite sua senha: "))
digitos = len(senha)

while  digitos != 8:
    print("Número inválido de digitos. ")
    senha = input("Tente novamente: ")
    digitos = len(senha)
    if digitos == 8:
        print("Senha válida, cadastro permitido.")
        break

else:
    print("Senha válida, cadastro permitido.")


