def categoria(i):

    if i <= 5:
        c = ("pre mirim")
    elif i <= 7:
        c = ("Mirim")
    elif i <= 11:
        c = ("infantil")
    elif i <= 15:
        c = ("infanto")
    elif i <= 17:
        c = ("juvenil")
    else:
        c = ("adulto")
    return c 

id1 = int(input("Me diga a idade do primeiro atleta: "))
id2 = int(input("Me diga a idade do segundo atleta: "))
id3 = int(input("Me diga a idade do terceiro atleta: "))

at1 = categoria(id1)
at2 = categoria(id2)
at3 = categoria(id3)

print(f"A categoria dos atletas, em ordem, o primeiro é {at1}, segundo é {at2} e o terceiro é {at3}")