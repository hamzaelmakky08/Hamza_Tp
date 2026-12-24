
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]

# 1. Afficher tous les équipements.
for i in range(len(equip)) :
    print(equip[i],end="\t")
print(end="\n")
# 2. Ajouter un équipement : "Défibrillateur".
equip.append("Défibrillateur")
# 3. Supprimer "Scanner".
equip.remove("Scanner")
# 4. Vérifier si "ECG" existe dans la liste.
for i in range(len(equip)) :
    if equip[i]== "ECG" :
        print(equip[i])
        break
# 5. Afficher les équipements dont le nom contient plus de 8 caractères.
for i in range(len(equip)) :
    s=0
    for j in range(len(equip[i])) :
        s+=1
    if s==8 :
        print(equip[i])
# 6. Afficher le nombre total d'équipements.
m=len(equip)
print(m)
# 7. Copier la liste dans une nouvelle variable.
n=equip.copy()

# 8. Afficher les deux listes
print(equip , end="\t")
print(end="\n")
print(n,end="\t")
