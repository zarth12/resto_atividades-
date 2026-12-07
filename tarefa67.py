print("67")
print()

numero = int(input("Me diga um numero inteiro: "))
maior = numero
while numero >= 0:
    if numero > maior:
        maior = numero
    
    numero = int(input("Me diga um numero inteiro: "))
print(f"O maior numero foi {maior}")
