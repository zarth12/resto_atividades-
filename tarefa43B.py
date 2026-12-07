print("Pode Votar ou não")
print()

a = int(input("Me diga o ano que voce nasceu"))
i = a - 2026
if i <= 16:
    print ("Voce pode votar")
else:
    print("Voce não pode votar")