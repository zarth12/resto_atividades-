print("Utilizando uma estrutura de repetição, faça um algoritmo que solicite o valor de “x” e que calcule os primeiros 30 termos da série abaixo:")
print()

n = int(input("Me diga um numero para x: "))
soma = 0 
for i in range(30):
    soma += n/(i+1)
print(f"a soma das equaçoes é :{soma:.2f}")
