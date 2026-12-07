import random

LIMITE_INFERIOR = 0
LIMITE_SUPERIOR = 100

print("Programa para adivinhar um número")
print()

a_adivinhar = random.randint(LIMITE_INFERIOR, LIMITE_SUPERIOR)

tentativa = 1
valor_informado = LIMITE_INFERIOR - 1

while valor_informado != a_adivinhar:
    print(f"Tentativa {tentativa}.")
    valor_informado = int(input(f"Informe um número entre {LIMITE_INFERIOR} e {LIMITE_SUPERIOR}: "))

    if valor_informado < a_adivinhar:
        print("O número é muito baixo. Tente novamente.")
    elif valor_informado > a_adivinhar:
        print("O número é muito alto. Tente novamente.")
    elif tentativa == 1:
        print("Você acertou o número de primeira!")
        print("Parabéns!")
    else:
        print(f"Você acertou o número depois de {tentativa} tentativas.")
    
    print()
    tentativa = tentativa + 1