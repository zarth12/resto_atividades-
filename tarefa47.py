#Faça um algoritmo que calcule o índice de massa corporal (IMC) e informe se o resultado está na faixa normal ou não, segundo a O.M.S.
#Mais informações:
#O que é o Índice de Massa Corporal? O índice de Massa Corporal (IMC) é uma fórmula que indica se um adulto está acima do peso, se está obeso ou abaixo do peso ideal considerado saudável.
#A fórmula para calcular o Índice de Massa Corporal é: peso / altura².
#Segundo a O.M.S., o índice normal é entre 18,5 e 25. Valores abaixo disso são considerados abaixo do peso recomendado. Valores superiores são considerados acima do peso recomendado.

print("massa corporal")
print()

h = float(input("Me diga a sua altura: "))
p = float(input("Me diga o seu peso:  "))

imc = p / (h*h)

if imc >= 18.5 and imc <= 25:
    print("Voce esta dentro do normal")
elif imc <= 18.5:
    print("Voce esta abaixo do peso saudavel")
else:
    print("voce esta a cima do peso ")