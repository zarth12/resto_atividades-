print("serviço militar")
print()

i = int(input("Qual é a sua idade: "))
s = input("Qual é o seu sexo M/F: ")

if s == "F":
    print("Como voce é mulher, voce não precisa se alistar ")
elif s == "M" and i == 18:
    print("voce deve fazer o alistamento militar ")
elif s == "M" and i < 18:
    print(f"voce ainda não pode fazer o alistamento militar, seu alistamento é daqui: {18 - i:.1f}")
else:
    print(f"voce deveria ter feito o alistamento militar a: {abs(18 - i):.1f}")
