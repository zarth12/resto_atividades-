def raiz(x, n):
    r = x ** (1/n)
    return r


print("voltando a questão 30")
print()

x = float(input("me diga um numero para X: "))
n = float(input("me diga um numero para N: "))

r = raiz(x,n)


print(f"A raiz é : {r}")