entrada = input("Digite um número inteiro: ")
if entrada.strip() == "":
    print("Dado inválido")
else:
    try:
        numero = int(entrada)
        print(f"O número digitado foi: {numero}")
    except ValueError:
        print("Isso não é um número inteiro válido.")