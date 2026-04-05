lista = []
for i in range(1, 6):
    n = input(f"Digite o {i}º número: ")
    lista.append(n)

print("Os números digitados foram:", ", ".join(lista))