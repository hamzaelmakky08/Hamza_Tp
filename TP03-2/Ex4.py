h = input("Choisir une chaîne de caractères : ")
sh = input("Choisir une sous-chaîne de caractères : ")

h = h.upper()
sh = sh.upper()

r = ""

for i in range(len(h)):
    r = ""
    for j in range(len(sh)):
        if i + j < len(h) and h[i + j] == sh[j]:
            r += h[i + j]
        else:
            break

    if r == sh:
        break

if r == sh:
    print(f"{sh} est présente à l'intérieur de la chaîne {h}")
else:
    print(f"{sh} n'est pas présente à l'intérieur de la chaîne {h}")

    