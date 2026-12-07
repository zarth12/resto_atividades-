print("PLANOS DE INTERNET")
print("1 - 300 Mbps")
print("2 - 600 Mbps")

plano = int(input("Escolha o plano: "))

if plano == 1:
    print("Você deseja alugar um roteador?")
    print("1 - Sim")
    print("2 - Não, vou utilizar meu próprio roteador")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        valor = 105.00
    else:
        valor = 95.00

elif plano == 2:
    print("Deseja contratar fidelidade?")
    print("1 - Sim")
    print("2 - Não")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        valor = 120.00
    else:
        valor = 150.00

else:
    print("Opção de plano inválida.")
    valor = 0

if valor > 0:
    print(f"\nValor mensal do plano: R$ {valor:.2f}")