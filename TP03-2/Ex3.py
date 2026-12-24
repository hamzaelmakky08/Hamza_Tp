h=input("choisi une chaine de caractere :")
r=""
i=0
while i<len(h):
    nb=0
    for c in h[i::] :
        if h[i]==c:
            nb=nb+1
        else:
            break
    r=r+h[i]+str(nb)
    i=i+nb
print(r)

