print("idade separada em dias,messes e anos ")
print()

anos = int(input("Me diga sua idade em anos: "))
meses = int(input("Me diga sua idade em messes: "))
dias = int(input("Me dia sua idade em dias: "))

total = (anos * 365) + (meses * 30) + dias

print("Sua idade em dias é: ", total)
