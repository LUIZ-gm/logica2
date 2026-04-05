print("*" * 30)
print("CÁLCULO DE GRANDEZAS ELÉTRICAS")
print("*" * 30)
print("1. Tensão (em Volt)")
print("2. Resistência (em Ohm)")
print("3. Corrente (em Ampére)")
print("4. Sair do programa")
print("*" * 30)

opcao = input("Qual grandeza deseja calcular? ")

if opcao == '1':
    r = float(input("Informe a Resistência (R): "))
    i = float(input("Informe a Corrente (I): "))
    u = r * i
    print(f"Tensão (U) = {u} V")
elif opcao == '2':
    u = float(input("Informe a Tensão (U): "))
    i = float(input("Informe a Corrente (I): "))
    r = u / i
    print(f"Resistência (R) = {r} Ω")
elif opcao == '3':
    u = float(input("Informe a Tensão (U): "))
    r = float(input("Informe a Resistência (R): "))
    i = u / r
    print(f"Corrente (I) = {i} A")
elif opcao == '4':
    print("Saindo...")
else:
    print("Opção inválida!")