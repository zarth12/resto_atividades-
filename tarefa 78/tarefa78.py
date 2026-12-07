from funcoes_area import area_esfera
from funcoes_area import area_cone
from funcoes_area import area_cubo
from funcoes_area import area_prisma
from funcoes_area import area_cilindro
from funcoes_area import area_piramide


while True:
    print("\n===== MENU =====")
    print("1 - Esfera")
    print("2 - Cone")
    print("3 - Cubo")
    print("4 - Prisma regular")
    print("5 - Cilindro")
    print("6 - Pirâmide de base quadrada")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        r = float(input("Digite o raio: "))
        print("Área da esfera:", area_esfera(r))

    elif opcao == 2:
        r = float(input("Digite o raio: "))
        h = float(input("Digite a altura: "))
        print("Área do cone:", area_cone(r, h))

    elif opcao == 3:
        a = float(input("Digite o lado: "))
        print("Área do cubo:", area_cubo(a))

    elif opcao == 4:
        l = float(input("Digite o comprimento: "))
        w = float(input("Digite a largura: "))
        h = float(input("Digite a altura: "))
        print("Área do prisma:", area_prisma(l, w, h))

    elif opcao == 5:
        r = float(input("Digite o raio: "))
        h = float(input("Digite a altura: "))
        print("Área do cilindro:", area_cilindro(r, h))

    elif opcao == 6:
        a = float(input("Digite o lado da base: "))
        h = float(input("Digite a altura: "))
        print("Área da pirâmide:", area_piramide(a, h))

    elif opcao == 0:
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")