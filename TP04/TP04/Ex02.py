equipements = {"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001": 
"Fonctionnel","ECH001": "Hors service"}

# 1. Afficher tous les équipements.

print(equipements.items())
# 2. Afficher l'état de l'équipement "IRM001".
print(equipements["IRM001"])
# 3. Ajouter un nouvel équipement "DEF001" avec l'état "Fonctionnel".
equipements.update({"DEF001" :"Fonctionnel"})
# 4. Modifier l'état de "ECH001" en "En maintenance".
equipements["ECG001"]="En maintenance"
# 5. Supprimer l'équipement "SCN001".
A=equipements.pop("SCN001")
# 6. Afficher uniquement les équipements fonctionnels.
for key , value in equipements.items() :
    if value== "fonctionnel" :
        print(key)
# 7. Compter le nombre total d'équipements.
len(equipements)
# 8. Compter le nombre d'équipements fonctionnels.
c=0
for key , value in equipements.items() :
    if value== "fonctionnel" :
        c+=1
print(c)
