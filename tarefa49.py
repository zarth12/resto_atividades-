#Crie um algoritmo que solicite que o usuário informe 3 valores e verifique se é possível formar um triângulo com eles. Condição para existência: a soma da medida de 2 lados deve ser maior que a medida do 3o lado (ou seja, todas as seguintes condições devem ser verdadeiras):
print("calculo para fazer um triangulo")
print()

x = float(input("me diga o primeiro lado: "))
y = float(input("me diga o segundo lado: "))
z = float(input("me diga o terceiro lado: "))

if x + y > z and y + z > x and z + x > y:
    print("Voce consegue fazer o triangulo")
else:
    print("voce não consegue fazer o triangulo")
    