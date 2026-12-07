import math

print("Potencia de radio")
print()

altura = float(input("Me diga a altura da sua antena em metros: "))
horizonte = 4.12 * math.sqrt(altura)

print (f"O raio que sua antena pega é: {horizonte:.2f}")


