p = ("P001", "Ahmed", 25, 1.75, 70.5)
print(p)
print("l'identifiant du patient:",p[0])
print("le nom du patient:",p[1])
print(" l'age du patient:",p[2])
print("la taille et le poids :",p[3],"/",p[4])
print("le nombre d'éléments du tuple:",len(p))
x= p.count("Ahmed")
if x>0:
    print(' le nom "Ahmed" existe dans le tuple')
else :
    print('le nom "Ahmed" n existe pas  dans le tuple')
#on ne peut pas modifier un élément dans une tuple

