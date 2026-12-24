ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]

# 1. Convertir la liste en ensemble.
S=set(ID)
# 2. Afficher les identifiants uniques.
for i in S :
    print(i)
# 3. Déterminer le nombre d'identifiants uniques.
nd =len(S)
print(nd)
# 4. Comparer le nombre d'éléments de la liste avec celui de l'ensemble.
nb=len(ID)
if nd>nb :
    print(f"{nd} > {nb}" )
else:
    print(f"{nd} < {nb}" )
# 5. Identifier les identifiants apparaissant plusieurs fois.
for i in S :
    print(i)

