print("Calculadora de Peso Cúbico")
print()

formato = str(input("Informe o formato do pacote (retangular ou cilindrico): "))

peso_fisico = float(input("Informe o peso físico (kg): "))

if formato == "retangular":

    altura = float(input("Informe a altura (cm): "))
    largura = float(input("Informe a largura (cm): "))
    comprimento = float(input("Informe o comprimento (cm): "))

    peso_cubico = (altura * largura * comprimento) / 6000

    print(f"O peso cúbico é: {peso_cubico:.2f} kg")

elif formato == "cilindrico":

    raio = float(input("Informe o raio (cm): "))
    comprimento = float(input("Informe o comprimento (cm): "))

    peso_cubico = (4 * raio * raio * comprimento) / 6000

    print(f"O peso cúbico é: {peso_cubico:.2f} kg")

else:

    print("Formato inválido!")

if formato == "retangular" or formato == "cilindrico":

    if peso_fisico >= peso_cubico:

        print(f"Os custos serão calculados pelo peso físico: {peso_fisico:.2f} kg")

    else:

        print(f"Os custos serão calculados pelo peso cúbico: {peso_cubico:.2f} kg")