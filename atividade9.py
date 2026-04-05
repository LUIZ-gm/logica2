litros = float(input("Litros vendidos: "))
tipo = input("Tipo (A-Álcool / G-Gasolina): ").upper()

preco_a = 2.89
preco_g = 4.95

if tipo == 'A':
    if litros <= 20:
        total = litros * preco_a * 0.97
    else:
        total = litros * preco_a * 0.95
elif tipo == 'G':
    if litros <= 20:
        total = litros * preco_g * 0.96
    else:
        total = litros * preco_g * 0.94
else:
    total = 0
    print("Tipo de combustível inválido.")

if total > 0:
    print(f"Valor total a pagar: R$ {total:.2f}")