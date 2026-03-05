print("Petit programme pour faire une moyenne de deux nombres !")

number1 = float(input("Entrez le premier nombre : "))
number2 = float(input("Entrez le deuxième nombre : "))

print(f"\n\nLa moyenne de {number1} et {number2} est : {(number1 + number2) / 2} !")


# Conversion CFP ► EUR
cfp_amount = float(input("Entrez le montant en CFP : "))
eur_amount = cfp_amount / 119.33
print(f"\n\nLe montant de {int(cfp_amount)} CFP correspond à {eur_amount:.2f} EUR !")