L=[19,12,19,0,4,93,15]
n=int(input("entrer le nombre "))
index=False
c=1
for i in range(len(L)):
    if n==L[i] :
        index=True
        c=c+i
        break
if index==True :
    print("existe en",c)
else :
    print("ne pas ici ")