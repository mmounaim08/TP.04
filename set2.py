# Ensembles - Exercice 2 : Identifiants en double

ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]

# 1, 2, 3
uniques = set(ID)
print("Identifiants uniques :", sorted(uniques))
print("Nombre d'identifiants uniques :", len(uniques))

# 4. Comparaison des tailles
print("Éléments dans la liste :", len(ID))
print("Éléments dans l'ensemble :", len(uniques))
print("Nombre de répétitions supprimées :", len(ID) - len(uniques))

# 5. Identifiants répétés
for identifiant in sorted(uniques):
    if ID.count(identifiant) > 1:
        print(identifiant, "apparaît", ID.count(identifiant), "fois")
