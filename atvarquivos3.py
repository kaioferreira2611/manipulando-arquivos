frutas = ["maçã", "banana","pera"]

frutas.append("Uva e Abacaxi")

with open("frutas.txt" ,'a') as arquivo:
    print(arquivo.read())

print(frutas)