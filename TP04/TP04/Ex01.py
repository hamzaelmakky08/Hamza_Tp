D={
    "identifiant" : "P001" ,
    "Nom " : "Ahmed",
    "Âge ": 25 ,
    "Taille" : 1.75  ,
    "Poids" : 70.5  ,
    "Groupe sanguin": "O+"
   }
# 1. Afficher le dictionnaire complet.
print(D)
# 2. Afficher le nom du patient.
print(D["Nom "])
# 3. Afficher son âge.
print(D["Âge "])
# 4. Afficher son groupe sanguin.
print(D["Groupe sanguin"])
# 5. Modifier son poids à 72.0.
D["Poids"]=72.0
# 6. Ajouter une clé "sexe" avec la valeur "M".
D.update({"sexe": "M"})
# 7. Supprimer la clé "taille".
D.pop("Taille")
# 8. Afficher toutes les clés.
print(D.keys())
# 9. Afficher toutes les valeurs.
print(D.values())
# 10. Parcourir le dictionnaire avec une boucle for.
for i in range(len(D)) :
    print(D[i])