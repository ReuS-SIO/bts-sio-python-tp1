from typing import Union

def addition():
    nb1 = float(input("Entrez le premier nombre : "))
    nb2 = float(input("Entrez le deuxième nombre : "))
    print(f"\n\nLe résultat de l'addition de {nb1} et {nb2} est : {nb1 + nb2} !")
    return nb1 + nb2 # Je return quand même au cas où on

addition()