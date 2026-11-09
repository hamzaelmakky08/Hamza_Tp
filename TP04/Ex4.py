h=input("choisir une chaine de caractere :")
sh=input("choisir une sous chaine de caractere :")
h=h.upper()
sh=sh.upper()
r=""
for i in h :
    for c in sh :
        if c==i :
            r+=c
            break
    if r==sh :
        break
if r==sh:
    print(f"{sh} est  présent à l'intérieur d'une chaîne plus grande {h}")
else:
    print(f"{sh} n'est pas présent à l'intérieur d'une chaîne plus grande {h}")