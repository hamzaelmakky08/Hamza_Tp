
h=input("choisir une chaine de caractere :")
a=""
c=0
p=""

for a in h:
    if a==p:
        c=c+1
    else:
        if p!="":
            a= a + p + str(c)
        p = a
        c = 1

a =a + p + str(c)

print("Chaîne d'entrée :", h)
print("Résultat affiché :", a)
