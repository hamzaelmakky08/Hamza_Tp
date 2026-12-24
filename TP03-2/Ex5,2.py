N=int(input("choisir la valeur de N :"))
if N>0 :
    for n in range(1,N+1) :
        s=0
        nb=len(str(n))
        for i in str(n) :
            c=int(i)**nb
            s=s+c
            if n==s :
                print(n)
elif N==0 :
    print("0")
else:
    print("ERREUR !!")

    