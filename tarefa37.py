print("Faça um algoritmo que solicite a temperatura em graus Celsius. Se a temperatura for de 27°C ou superior, informe a mensagem “Temperatura elevada”. Para outras temperaturas, mostre a mensagem “Temperatura ok”.")
print()

t = float(input("Me diga a sua temperatura em graus celsius: "))
if t >= 27:
    print("Temperatura elevada")
else:
    print("Temperatura OK")
