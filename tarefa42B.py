print("Valor da Agua")
print()

c = float(input("Me diga o consumo deste mes: "))
if c <= 12000:
    print(f"O valor da sua conta é de: {c *  0.0052}")
else:
    print(f"O valor da sua conta é de: {c * 0.0073}")
    