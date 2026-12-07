from funcoes_ano import eh_bissexto

def numero_de_dias(ano, mes):
    if mes == 2:
        if eh_bissexto(ano):
            return 29
        else:
            return 28
    elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
        return 30
    else:
        return 31


ano = int(input("Digite o ano: "))
mes = int(input("Digite o mês: "))

dias = numero_de_dias(ano, mes)

print("O mês", mes, "do ano", ano, "possui", dias, "dias.")