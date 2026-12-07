print("TABUADA")
print()

numero = int(input("Digite o número que deseja ver a tabuada: "))

contador = 1

while contador <= 10:
    print(numero, "x", contador, "=", numero * contador)
    contador = contador + 1
