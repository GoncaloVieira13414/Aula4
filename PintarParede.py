
comprimento = float(input("Qual é o comprimento da parede?"))
largura = float(input("Qual é a largura da parede?"))
area = comprimento * largura
litros = area / 2
arrendondado = round(litros,2)
valor = (litros%2) + litros * 15
print()
print("A area da parede é",area,"")
print()
print("A quantidade de tinta necesária é",arrendondado)
print()
print("Para pintar a parede vai ser preciso",valor)