def area_esfera(r):
    return 4 * 3.14 * r ** 2


def area_cone(r, h):
    return 3.14 * r * (r + (r ** 2 + h ** 2) ** 0.5)


def area_cubo(a):
    return 6 * a ** 2


def area_prisma(l, w, h):
    return 2 * (l * w + l * h + w * h)


def area_cilindro(r, h):
    return 2 * 3.14 * r * (r + h)


def area_piramide(a, h):
    return a ** 2 + 2 * a * ((a / 2) ** 2 + h ** 2) ** 0.5