print("A temperatura ideal para a água de um chimarrão varia entre 65°C e 76°C. Faça um algoritmo que, dada a temperatura da água, informe se ela está boa para fazer um chimarrão, se está muito fria ou se está muito quente.")
print()

t = float(input("Qual a temperatura da agua do seu chimarrão: "))
if t > 76:
    print("Sua agua esta muito quente")
elif t < 65:
    print("sua agua esta fria")
else:
    print("sua agua esta no ponto ideal")
    