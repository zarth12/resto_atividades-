from funcoes_par import eh_par

numero = int(input("Digite um número inteiro: "))

if eh_par(numero):
    print("O número é par")
else:
    print("O número é ímpar")