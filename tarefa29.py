print("Calculo da area de um cone")
print()

r =float(input("Me diga o raio do seu cone: "))
s =float(input("Me diga a geratriz do seu cone: "))
c =3.1415 * r * s + 3.1415 * (r*r)

print(f"A area da superficie do seu cone é de: {c:.2f}")
