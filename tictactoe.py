def remplacer_case(l: int, c: int, jeton: str, grille: list[list[str]]) -> None:
    """
    Fonction pour remplacer les tirets par x ou o
    :param l: ligne
    :param c: colonne
    :param jeton: x ou 0
    :param grille: grille de tic-tac-toe
    """
    grille[l][c] = jeton
    #afficher la grille
    for ligne in grille:
        print(ligne)

grille = [
    ["_", "_", "_"],
    ["_", "_", "_"],
    ["_", "_", "_"]
]
#remplacer_case(0,0, "x", grille)

# demander x ou o
# TODO : ajouter la validation
jeton = input("Veux-tu les x ou les o ? ")
# boucle pour chaque tour
while True:
    print("Tour de ", jeton)
    # demander où on joue
    while True:
        try: # la gestion d'erreurs
            l = int(input("Dans quelle ligne tu veux jouer ? "))
            c = int(input("Dans quelle colonne tu veux jouer ? "))
            # si la case est déja prise : on ne peut pas jouer là
            if grille[l][c] == "_":
                break
        except:
            print("Erreur, entrer des valeurs entre 0, 1 et 2")
    remplacer_case(l, c, jeton, grille)
    # TODO : si on remplie une ligne : gagner et terminer la partie
    gagnant = ""
    for i in range(3):
        if grille[i][0] == grille[i][1] == grille[i][2] != "_":
            gagnant = grille[i][0]

    if gagnant != "":
        break

    if jeton == "x":
        jeton = "o"
    else:
        jeton = "x"
# Annoncer le gagnant
print("Le gagnant est", gagnant)

# TODO : Défi : faire jouer l'ordinateur avec ou sans stratégie