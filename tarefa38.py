print("“Sua idade, seu desconto!”. Esse é o slogan da promoção feita por uma loja. A cada compra, o cliente receberá a sua idade como desconto na sua compra, com um limite máximo de 45% de desconto. Sabendo disso, construa um algoritmo que solicite o valor da compra do cliente e a sua idade e, com base nisso, calcule o valor final a pagar.")
print()

v = float(input("Me diga o valor da sua compra: "))
i = int(input("Me diga agora sua idade: "))
d = (v * i) / 100

if i <= 45:
    print(f"O valor final da sua compra ficou no valor de {v - d:.2f}")
else:
    print(f"Sua compra ficou {v:.2f}")