patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]

# 1. Fusionner les deux listes.
patient_C=patient_A+patient_B
# 2. Calculer la moyenne des mesures des deux patients. 
my=(sum(patient_C))/len(patient_C)
# 3. Trouver la valeur maximale. 
mx=max(patient_C)
# 4. Trouver la valeur minimale.
mn=min(patient_C)
# 5. Afficher les mesures supérieures à 37.5.
for i in range(len(patient_C)) :
    if patient_C[i]>37.5 :
        print(patient_C[i])
# 6. Créer une nouvelle liste contenant les mesures des deux patients triés par ordre croissant.
l=patient_C.sort()

