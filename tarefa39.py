print("Uma loja fornece 2 meios de pagamento aos seus clientes: dinheiro ou cartão. Clientes que optem por pagar suas compras em dinheiro recebem 3% de desconto. Construa um algoritmo que solicite o valor de uma compra e o meio de pagamento (que pode ser 1 = dinheiro ou 2 = cartão). Apresente o valor final a ser pago, já com o desconto (caso aplicável)")
print()

v = float(input("Me diga o valor da sua compra: "))
m = float(input("Me diga o metodo de pagamento 1/2: "))
d = (v * 3 / 100)
vf = (v - d)
if m == 1:
    print(f"Ja que o metodo de pagamento e dinheiro, voce tem um desconto! Sua compra fica no valor de: {vf:.2f}")
else:
    print("Ja que voce escolhei cartão, o valor da sua compra continua o mesmo")

