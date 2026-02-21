
frase = input("inserisci una frase\n")

lettere = {}

for l in frase:
    if l  in lettere:
        lettere[l]= lettere[l]+1
    else:
        lettere[l]=1

print(lettere)