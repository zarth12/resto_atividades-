print("digite numeros")
print()
soma = 0 

numero = int(input("Me diga um numero: "))

while numero != 0:
    soma = soma + numero
    numero = int(input("Me diga um numero: "))
print(f"A soma dos valores que voce mandou ate acertar foi de: {soma:.2f}")
