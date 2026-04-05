velocidade = float(input("Digite a velocidade do carro (km/h): "))
limite = 80

if velocidade > limite:
    excedido = velocidade - limite
    multa = excedido * 50
    print(f"Você foi multado!")
    print(f"Limite = {limite}Km/h")
    print(f"Excedeu {excedido}Km/h")
    print(f"Valor da multa: R$ {multa:.2f}")
else:
    print("Velocidade dentro do limite permitida.")