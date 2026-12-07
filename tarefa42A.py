print("Valor da Luz")
print()

c = float(input("Me diga o consumo deste mes: "))
if c <= 150:
    print(f"O valor da sua conta é de: {c * 0.9568}")
else:
    print(f"O valor da sua conta é de: {c * 1.0674}")
    