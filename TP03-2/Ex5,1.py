n=int(input("choisir la valeur de n :"))
s=0
nb=len(str(n))
if n>=0 :
    for i in str(n) :
        c=int(i)**nb
        s=s+c
        if n==s :
            print(f"{n} est un nombre d'Armstrong ")
        else :
            print(f"{n} n'est pas un nombre d'Armstrong ")
else :
    print("ERREUR !!")

    