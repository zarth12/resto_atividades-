print("quantidade de acertos")
print()
#Construa um algoritmo que solicite a quantidade total de questões de uma avaliação e a quantidade de questões que um aluno acertou. Depois, calcule o percentual de acertos e apresente-o junto com uma mensagem conforme a relação a seguir:
#80% ou mais: “Parabéns!”
#70% ou mais: “Você foi bem, mas estude mais.”
#50% ou mais: “Você precisa estudar mais!”
#Outras situações: “Você precisa estudar BEM mais!”

q = int(input("Qual é a quantidade de questoes da prova: "))
ac = int(input("Qual a quantidade que voce acertou: "))

m = ac/q * 100

if m >= 80:
    print("parabens")
elif m >= 70:
    print("voce foi bem, mas estude mais ")
elif m >= 50:
    print("voce precisa estudar mais")
else:
    print("voce precisa estudar bem mais ")
