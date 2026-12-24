identifiant = "  p001-2026  "

print("Chaîne initiale :", identifiant)

identifiant = identifiant.strip()
identifiant = identifiant.upper()
identifiant = identifiant.replace("-", "_")

print("Commence par P001 :", identifiant.startswith("P001"))
print("Contient 2026 :", "2026" in identifiant)

print("Résultat final :", identifiant)

