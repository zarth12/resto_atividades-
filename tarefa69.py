print("conversão de 4 numeros")
print("======================")
print()


def inversa(numero):
    i = 1/ numero
    return i 

n1 = float(input("Me diga um numero: "))
n2 = float(input("Me diga mais um numero: "))
n3 = float(input("Agora mais um: "))
n4 = float(input("E finalmente o ultimo numero: "))

in1 = inversa(n1)
in2 = inversa(n2)
in3 = inversa(n3)
in4 = inversa(n4)

print(f"O inverso dos numeros em ordem é: {in1}, {in2}, {in3} e {in4}")

