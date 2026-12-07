print("algoritimo fatorial")
print()
contador = 1
fatorial = 1
numero = int(input("Me informe um numero inteiro: "))

while contador <= numero:
    fatorial = fatorial * contador
    contador = contador + 1 
print(f"o fatorial do numero {numero} é {fatorial}")
