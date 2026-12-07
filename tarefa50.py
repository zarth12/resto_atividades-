print("SUA GERAÇÃO")
print()

ano = int(input("Me diga o ano em que voc nasceu: "))

if ano <= 1940 and ano >= 1959:
    print("Voce é da geração baby boomer")
elif ano <= 1960 and ano >= 1979:
    print("Voce é da geração X")
elif ano <= 1980 and ano >=1994:
    print("Voce é da geração Y")
elif ano <= 1995 and ano >= 2009:
    print("Voce é da geração Z")
elif ano <= 2010 and ano >= 2024:
    print("Voce e da geração Alpha")
elif ano <= 2025:
    print("Voce é da geração Beta")
else:
    print("sua geração não tem classificação")
