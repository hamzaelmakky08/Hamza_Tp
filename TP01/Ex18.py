

# Saisie de la durée
minutes = int(input("Entrez la durée de l'expérience en minutes : "))

# Conversion en heures et minutes
heures = minutes // 60
minutes_restantes = minutes % 60

# Affichage du résultat
print("La durée de l'expérience est :", heures, "heures et", minutes_restantes, "minutes.")


