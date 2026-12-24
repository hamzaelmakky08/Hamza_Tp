phrase = input("Saisir une phrase relative au domaine biomédical : ")
print("Majuscules :", phrase.upper())
print("Minuscules :", phrase.lower())
print("Nombre de caractères :", len(phrase))
mots = phrase.split()
print("Nombre de mots :", len(mots))
voyelles = "aeiouyAEIOUY"
n = 0
for i in phrase:
    if i in voyelles:
        n += 1
print("Nombre de voyelles :", n)
for i in mots:
    print(i)
plus_long = mots[0]
for i in mots:
    if len(i) > len(plus_long):
        plus_long = i
print("Le mot le plus long :", plus_long)

