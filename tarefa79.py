print("dobro de um numero valido")
print()

try:
     n = float(input("digite um numero: "))
     d = n*2
     print(f"o dobro do seu numero é: {d:.2f}")
except:
     print("Numero Invalido")