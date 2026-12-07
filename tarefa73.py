import math

def coffee(tc,ta,t):
    cafe = (tc - ta) * math.e**(-0.08 ** t) +ta
    return cafe

print("Temperatura do cafe")
print()

tc = float(input("Qual a temperatura da cafeteira: "))
ta = float(input("Qual a temperatura ambiente: "))
t = float(input("Quanto tempo a xicara ficou parada: "))


cafe = coffee(tc,ta,t)

print(f"A temperatura do cafe é de: {cafe:.2f}")