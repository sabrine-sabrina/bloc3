secret_number = 37
essais = 0

number = int(input("Enter a number: "))

while number != secret_number:
    essais += 1

    if number > secret_number:
        print("Trop grand")
    elif number < secret_number:
        print("Trop petit")

    number = int(input("Enter a number: "))
essais += 1
print("Bravo! Trouvé dans", essais, "essais!")