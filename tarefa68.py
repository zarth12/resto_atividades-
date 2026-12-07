print("Conversão de temperaturas")
print("=========================")
print()

def converter(c):
    f = (9 * c +160) / 5
    return f 

v1 = float(input("Me diga a sua temperatura em graus celsius: "))
v2 =  float(input("Me diga mais uma temperatura: "))

t1 = converter(v1)
t2 = converter(v2)

print(f"As temperaturas transformadas são {t1:.2f} e {t2:.2f} ")
