positivos = 0
negativos = 0
zeros = 0

contador = 0

while contador < 15:
    numero = int(input("Digite um número inteiro: "))

    if numero > 0:
        positivos = positivos + 1
    elif numero < 0:
        negativos = negativos + 1
    else:
        zeros = zeros + 1

    contador = contador + 1

print(f"Quantidade de valores positivos: {positivos}")
print(f"Quantidade de valores negativos: {negativos}")
print(f"Quantidade de zeros: {zeros}")
