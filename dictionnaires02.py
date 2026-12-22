# Dictionnaires - Exercice 2 : Équipements biomédicaux

equipements = {"ECG001": "Fonctionnel", "IRM001": "En maintenance",
               "SCN001": "Fonctionnel", "ECH001": "Hors service"}

print(equipements)
print("État de IRM001 :", equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] = "En maintenance"
del equipements["SCN001"]

print("Équipements fonctionnels :")
nb_fonctionnels = 0
for code, etat in equipements.items():
    if etat == "Fonctionnel":
        print(" -", code)
        nb_fonctionnels += 1
print("Nombre total :", len(equipements))
print("Nombre de fonctionnels :", nb_fonctionnels)
