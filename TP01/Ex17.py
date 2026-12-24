

# Saisie du nombre de bases
A = int(input("Entrez le nombre de bases A : "))
T = int(input("Entrez le nombre de bases T : "))
G = int(input("Entrez le nombre de bases G : "))
C = int(input("Entrez le nombre de bases C : "))

# Calcul du nombre total de bases
total = A + T + G + C

# Calcul du pourcentage GC
if total > 0:
    GC = ((G + C) / total) * 100

    # Affichage du résultat
    print("Le pourcentage de GC est :", GC, "%")
else:
    print("Erreur : le nombre total de bases doit être supérieur à zéro.")

