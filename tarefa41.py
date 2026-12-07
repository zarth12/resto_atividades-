print("consumo de internet")
print()

c = float(input("Me diga o seu consumo do mes: "))
if c > 100:
    vt = (c - 100) * 5
    print(f"O valor da sua conta é de: {55+vt:.2f}")
else:
    print("O valor a ser pago é de: 55")