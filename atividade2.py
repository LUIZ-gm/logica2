n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
n3 = float(input("Digite o terceiro número: "))

numeros = [n1, n2, n3]
soma = sum(numeros)
media = soma / 3

print("**********")
print(f"maior = {max(numeros)}")
print(f"menor = {min(numeros)}")
print(f"soma = {soma}")
print(f"media = {media}")