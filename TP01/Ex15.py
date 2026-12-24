

# Saisie des données
quantite = float(input("Entrez la quantité d'ADN (en ng) : "))
volume = float(input("Entrez le volume de solution (en µL) : "))

# Calcul de la concentration
if volume > 0:
    concentration = quantite / volume

    # Affichage du résultat
    print("La concentration d'ADN est :", concentration, "ng/µL")
else:
    print("Erreur : le volume doit être supérieur à zéro.")

