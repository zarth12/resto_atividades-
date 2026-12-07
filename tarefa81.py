print("dobro de um numero valido")
print()

try:
     n1 = float(input("digite um numero: "))
     n2 = float(input("digite mais um numero: "))
     d = n1/n2
     print(f"o dobro do seu numero é: {d:.2f}")
except ZeroDivisionError as q:
     print("Numero não pode ser 0")

except Exception:
     print("numero invalido")
     