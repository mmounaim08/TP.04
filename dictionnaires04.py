# Dictionnaires - Exercice 4 : Plusieurs patients

patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5},
}

for code, infos in patients.items():
    print(code, ":", infos)
print("Nom de P002 :", patients["P002"]["nom"])
print("Température de P003 :", patients["P003"]["temperature"])
patients["P004"] = {"nom": "Fatima", "age": 35, "temperature": 37.0}
patients["P001"]["age"] = 26

total = 0
for infos in patients.values():
    total += infos["temperature"]
print("Température moyenne :", round(total / len(patients), 2))

print("Patients avec une température > 37.0 :")
for code, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(" -", code, infos["nom"], infos["temperature"])
print("Nombre total de patients :", len(patients))
