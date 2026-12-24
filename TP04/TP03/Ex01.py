service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}

# 1. Afficher les patients du service A.
for i in service_A :
    print(i)
# 2. Afficher les patients du service B.
for i in service_B :
    print(i)
# 3. Identifier les patients suivis par les deux services.
c=service_A.intersection(service_B)
print(c)
# 4. Identifier les patients suivis uniquement par le service A.
m=service_A.difference(service_B)
print(m)
# 5. Identifier les patients suivis uniquement par le service B.
n=service_B.difference(service_A)
print(n)
# 6. Identifier tous les patients suivis par au moins un des deux services.
s=service_A.union(service_B)
# 7. Calculer le nombre total de patients distincts.
nb=len(s)
