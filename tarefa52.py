print("operaçoes de 2 numeros inteiros")
print()

n1 = int(input("Me diga um numero inteiro: "))
n2 = int(input("Me diga outro numero inteiro: "))

o = str(input("Informe a ooperação: "))

if o == "+":
    print(f"O resultado da operação é: {n1 + n2:.2f}")
elif o == "-":
    print(f"O resultado da operação é: {n1 - n2:.2f}")
elif o == "*":
    print(f"O resultado da operação é: {n1 * n2:.2f}")
elif o == "/":
    print(f"O resultado da operação é: {n1 / n2:.2f}")
elif o == "**":
    print(f"O resultado da operação é: {n1 ** n2:.2f}")
else:
    print(f"O resultado da operação é: {n2 **(1/n1):.2f}")