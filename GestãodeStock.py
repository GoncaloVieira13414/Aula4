
produto1 = str(input("Qual vai ser o primeiro produto?"))
preco1 = float(input("Qual vai ser o preço do produto?"))
stock1 = float(input("Qual vai ser o stock do produto?"))
valorstock1 = preco1 * stock1
print()

produto2 = str(input("Qual vai ser o segundo produto?"))
preco2 = float(input("Qual vai ser o preço do produto?"))
stock2 = float(input("Qual vai ser o stock do produto?"))
valorstock2 = preco2 * stock2
print()

produto3 = str(input("Qual vai ser o terceiro produto?"))
preco3 = float(input("Qual vai ser o preço do produto?"))
stock3 = float(input("Qual vai ser o stock do produto?"))
valorstock3 = preco3 * stock3

stocktotal = stock1 + stock2 + stock3

print()
print()
print("Artigo1:")
print("Nome do produto:",produto1,"\nPreço:",preco1,"\nStock:",stock1,"Valor total:",valorstock1)
print()
print("Artigo2:")
print("Nome do produto:",produto2,"\nPreço:",preco2,"\nStock:",stock2,"Valor total:",valorstock2)
print()
print("Artigo3:")
print("Nome do produto:",produto3,"\nPreço:",preco3,"\nStock:",stock3,"Valor total:",valorstock3)
print("\nStock Total da Loja:",stocktotal)




