
destino = str(input("Qual é o destino/local da viagem?"))
km = float(input("Qual é a distância da viagem em Quilometros?"))
precocomb = float(input("Qual é o preço do combustível por 1 litro em euros?"))
litros = int(input("Quantos litros gasta por 100km?"))
diasestadia = int(input("Quantos dias vão ficar no hotel?"))
custodohotel = float(input("Quanto é o custo médio do hotel?"))
custototal = custodohotel + custocomb
consumomedio = litros * km / 100
custocomb =  precocomb * litros

print()
print("Destino:",destino,"\nDistância:",km,"km","\nCusto do combustível:",custocomb,"\nConsumo Médio do Carro:",consumomedio,"\nCusto do Hotel:",custodohotel,"\nCusto total da viagem:",custototal)