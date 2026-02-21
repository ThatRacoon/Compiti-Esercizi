import random

lotteria = []

for i in range(5) :
    lotteria.append(random.randint(1,99))

n = input("Inserisci un nuemero che pensi verrà estratto\n")

v=False
print("Numeri estratti:")
for i in range(5):
    print(lotteria[i])
    if n == lotteria[i]:
        v=True

if v:
    print("Hai Vinto!!!!!!")
else:
    print("IL tuo numero non èstato estratto")