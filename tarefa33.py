import math
print("Um termistor é um dispositivo cuja resistência varia em função da temperatura. Para um determinado termístor NTC, o fabricante especifica que pode-se obter a temperatura em graus Celsius a partir da resistência apresentada através da equação a seguir: ")
print()

r = float(input("Me dia a resistencia do seu termistor: "))
tc =(1 / ((298.15 ** -1) + (3950 ** -1) * math.log10(r/10000))) -273.15

print(f"O valor em graus celsios é de: {tc:.2f}")
