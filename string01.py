# Chaînes - Exercice 1 : Nettoyage des données

identifiant = " p001-2026 "

print("Initiale :", repr(identifiant))
resultat = identifiant.strip()
resultat = resultat.upper()
resultat = resultat.replace("-", "_")
print("Commence par P001 :", resultat.startswith("P001"))
print("Contient 2026 :", "2026" in resultat)
print("Résultat final :", resultat)
