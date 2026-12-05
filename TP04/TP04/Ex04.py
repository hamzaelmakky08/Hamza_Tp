patients = { "P001": { "nom": "Ahmed", "age": 25, "temperature": 37.1 }, "P002": { 
"nom": "Sara", "age": 30, "temperature": 36.8 }, "P003": { "nom": "Youssef", 
"age": 40, "temperature": 37.5 }}

# 1. Afficher les informations de tous les patients.
print(patients.items())
# 2. Afficher le nom du patient "P002".
print(patients["P002"]["nom"])
# 3. Afficher la température du patient "P003".
print(patients["P003"]["temperature"])
# 4. Ajouter un quatrième patient.
patients.update({"P004":{""}})
# 5. Modifier l'âge du patient "P001".
patients["P001"]["age"]=45
# 6. Calculer la température moyenne des patients.
t=patients["P001"]["temperature"]+patients["P002"]["temperature"]+patients["P003"]["temperature"]
tm=t/3
# 7. Afficher les patients dont la température enregistrée est supérieure à 37.0.
for i in range(1,4) :
    c=patients["P00i"]["temperature"]
    if c>37.0 :
        print(patients["P00i"])
# 8. Afficher le nombre total de patients.
print(len(patients))