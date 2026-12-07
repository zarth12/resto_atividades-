print("raiz de um numero valido")
print()

try:
     n = float(input("digite um numero: "))
     d = n**0.5
     print(f"a raiz do seu numero é: {d:.2f}")
except:
     print("Numero Invalido")