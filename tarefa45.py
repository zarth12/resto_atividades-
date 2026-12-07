print("Idade de atletas")
print()
#Faça um algoritmo que solicite a idade de um atleta e que apresente a categoria na qual ele se encaixa. As categorias são:
#Pré-mirim: até 5 anos
#Mirim: de 6 a 7 anos
#Infantil: de 8 a 11 anos
#Infanto: de 12 a 15 anos
#Juvenil: de 16 a 17 anos
#Adulto: 18 anos ou mais

i = int(input("Qual é sua idade: "))

if i <= 5:
    print("Voce se encaixa na categoria Pre mirim")
elif i <= 7:
    print("voce é Mirim")
elif i <= 11:
    print("voce é infantil")
elif i <= 15:
    print("voce é infanto")
elif i <= 17:
    print("voce é juvenil")
else:
    print("voce é da categoria adulto")