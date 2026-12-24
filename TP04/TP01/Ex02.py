
f = [72, 75, 80, 78, 85, 90, 76, 82]

# 1. Afficher toutes les fréquences.
for i in range(len(f)) :
    print(f[i] , end="\t")
print(end="\n")
# 2. Ajouter une nouvelle mesure.
f.append(168)

# 3. Trier les fréquences par ordre croissant.
f.sort()
print(f)
# 4. Trier les fréquences par ordre décroissant.
f.sort(reverse= "true")
print(f)
# 5. Compter le nombre de mesures égales à 80.
c=0
for i in range(len(f)) :
    if f[i]==80 :
        c+=1
print(c)

m=f.count(80)
print(m)

# 6. Rechercher si la fréquence 90 existe dans la liste.
for i in range(len(f)) :
    if f[i]==90 :
        print(f"90 est exeste")
# 7. Créer une nouvelle liste contenant uniquement les fréquences supérieures à 80.
F=[]
for i in range(len(f)) :
    if f[i]>80 :
        F.append(f[i])
    
# 8. Calculer la moyenne des fréquences.
s=sum(f)
my=s/len(f)
