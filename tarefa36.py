print("Faça um algoritmo que solicite 2 números inteiros. Caso a diferença entre eles seja 10 ou menos, mostre a mensagem “Os valores muito próximos”; caso contrário, mostre a mensagem “Ok”.")
print()

a = int(input("Me diga um numero inteiro: "))
b = int(input("Agora me diga outro numero inteiro: "))

d = abs(a-b)
if d < 10:
    print("os valores são muito proximos")
else: 
    print("OK")