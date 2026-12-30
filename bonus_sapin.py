hauteur = int(input("Hauteur : "))
for n in range(1, hauteur + 1):
    espaces = " " * (hauteur - n)
    etoiles = "*" * (2 * n - 1)
    print(espaces + etoiles)