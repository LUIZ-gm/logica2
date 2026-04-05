usuario = input("Usuário: ")
senha = input("Senha: ")

login1 = (usuario == "atila" and senha == "12345")
login2 = (usuario == "olivi" and senha == "54321")

if login1 or login2:
    print("Seja bem vindo!")
else:
    print("Usuário e senha não conferem")