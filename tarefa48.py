#Faça um algoritmo que solicite a sigla de um estado brasileiro e que devolva para o usuário a que região (sul, centro-oeste, norte, …) ele pertence.
print("Algoritmo para informar a região do estado")
print()
e = str(input("Informe a sigla de um estado brasileiro: ")).upper()
norte = ["AC","AP","AM","PA","RO","RR","TO"]
nordeste = ["AL","BA","CE","MA","PB","PE","PI","RN","SE"]
centro_oeste = ["GO","MT","MS","DF"]
sudeste = ["ES","MG","RJ","SP"]
sul = ["PR","RS","SC"]
if e in norte:
    print("Região Norte")
elif e in nordeste: 
    print("Região Nordeste")
elif e in centro_oeste:
    print("Região Centro-Oeste")
elif e in sudeste:
    print("Região Sudeste")
elif e in sul:
    print("Região Sul")