from funcoes_par import eh_par

numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

par1 = eh_par(numero1)
par2 = eh_par(numero2)

if par1 and par2:
    print("Ambos são pares")
elif not par1 and not par2:
    print("Ambos são ímpares")
else:
    print("Um é par e o outro é ímpar")