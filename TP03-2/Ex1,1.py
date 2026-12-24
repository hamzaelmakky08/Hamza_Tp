n=int(input("choisir la valeur de n : "))
s=0
if n>0 :
    for i in range(1,n//2+1) :
        if n%i==0 :
            s=s+i
    if n==s :
        print(f"{n} est un nombre parfait")
    else :
        print(f"{n} n'est pas un nombre parfait")
elif n<0 : 
    print("ERREUR !!")
else:
    print("0")
    