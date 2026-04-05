preco = float(input("Preço total da venda: R$ "))
print("Formas de Pagamento:\n1-Espécie\n2-Débito\n3-Crédito\n4-PIX")
forma = input("Escolha a opção: ")

if forma == '1':
    desconto = 0.10
elif forma == '2':
    desconto = 0.05
elif forma == '3':
    desconto = 0.03
elif forma == '4':
    desconto = 0.075
else:
    desconto = 0
    print("Opção inválida! Sem desconto aplicado.")

valor_final = preco * (1 - desconto)
print(f"Valor final a ser pago: R$ {valor_final:.2f}")