import math 
print("Calculo do teorema de pitagoras")
print()

ca =float(input("Me diga seu cateto adiacente: "))
co =float(input("me diga seu cateto oposto: "))
h = math.sqrt((ca * ca) + (co * co))

print (f"Sua hipotenusa tem o valor de: {h:.2f}")

