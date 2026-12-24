
# Saisie du nombre de bases
A = int(input("Entrez le nombre de bases A : "))
T = int(input("Entrez le nombre de bases T : "))
G = int(input("Entrez le nombre de bases G : "))
C = int(input("Entrez le nombre de bases C : "))

# Calcul de la masse molaire totale
masse = (A * 313) + (T * 304) + (G * 329) + (C * 289)

# Affichage du résultat
print("La masse molaire totale de la séquence d'ADN est :", masse, "g/mol")

