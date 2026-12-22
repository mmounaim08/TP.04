# Dictionnaires - Exercice 1 : Fiche d'un patient

patient = {"id": "P001", "nom": "Ahmed", "age": 25, "taille": 1.75,
           "poids": 70.5, "groupe_sanguin": "O+"}

print(patient)
print("Nom :", patient["nom"])
print("Âge :", patient["age"])
print("Groupe sanguin :", patient["groupe_sanguin"])
patient["poids"] = 72.0
patient["sexe"] = "M"
del patient["taille"]
print("Clés :", list(patient.keys()))
print("Valeurs :", list(patient.values()))
for cle, valeur in patient.items():
    print(cle, ":", valeur)
