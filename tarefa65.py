print("digite numeros inteiros")
print()

numero = int(input("Me diga um numero inteiro: "))
par = 0
impar = 0

while numero != 0:
    if numero % 2 == 0:
        par = par + 1
    else :
        impar = impar + 1
    numero = numero =  int(input("Me diga um numero inteiro: "))
    
print (f"A quantidade de numeros pares é {par:.2f} e a quantidade de numeros impares é {impar:.2f}")
