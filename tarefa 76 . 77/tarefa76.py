from funcoes_ano import eh_bissexto

ano = int(input("Digite o ano: "))

if eh_bissexto(ano):
    print("O ano", ano, "é bissexto")
else:
    print("O ano", ano, "não é bissexto")
    