constantes = {"temperature": 37.2, "frequence_cardiaque": 78, "frequence_respiratoire": 16, 
"saturation_oxygene": 98}
# 1. Afficher toutes les constantes.
print(constantes.items())
# 2. Afficher la température.
print(constantes["temperature"])
# 3. Modifier la fréquence cardiaque à 82.
constantes["temperature"]= 82
# 4. Ajouter une nouvelle constante : "pression_arterielle".
constantes.update({"pression_arterielle":""})
# 5. Afficher toutes les clés et leurs valeurs.
for key , value in constantes.items() :
    print(key ,":", value)
# 6. Calculer la moyenne des valeurs numériques du dictionnaire.
s=0
i=0
constantes.pop("pression_arterielle")
for key , value in constantes.items() :
    if value >0 :
        s+=value
        i+=1
my=s/i
print("my=", my)
# 7. Créer une liste contenant uniquement les noms des constantes.
l=[]
l=constantes.values()
