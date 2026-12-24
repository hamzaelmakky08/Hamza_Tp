t= [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
# 1. Afficher la liste des températures.
print(t)

# 2. Afficher la première et la dernière température.
print(t[0])

# 3. Afficher la température enregistrée à la troisième heure.
print(t[2])
for i in range(len(t)) :
    if i==3 :
        print(t[2])
# 4. Ajouter une nouvelle température : 37.2.
t.append(37.2)
print(t)
# 5. Modifier la deuxième température par 37.0.
for i in range(len(t)) :
    if i == 1 :
        t[i]=37.0
print(t)
# 6. Supprimer la température 38.2.
t.pop(3)
print(t)
# 7. Afficher le nombre de températures enregistrées.
print(t[3])
# 8. Calculer la température moyenne.
s=0
for i in range(len(t)) :
    s+=i
my=s/len(t)
print(my)
# 9. Afficher la température maximale et minimale.
print(max(t))
print(min(t))
# 10. Afficher les températures supérieures à 37.5 °C.
for i in range(len(t)) :
    if t[i]> 37.5 :
        print(t[i])
        