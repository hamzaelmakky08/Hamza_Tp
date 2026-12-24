rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

print(rapport)

print("Nombre de caractères :", len(rapport))

print("Nombre d'apparitions de ECG :", rapport.count("ECG"))

print("Contient Normal :", "Normal" in rapport)

nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(nouveau_rapport)

lignes = rapport.splitlines()
print(lignes)

