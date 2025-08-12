arquivos = input('digite sua fruta')

with open("frutas.txt" ,'a') as arquivo:
    arquivo.write(arquivos + " | " + "n")
