n=int(input("choisir un nombre n :"))
for i in range(1,n+1) :
    for j in range(1,n+1) :
        c=i*j
        print(f"{c:2d}",end="\t")
    print()


