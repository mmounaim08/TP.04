patient = ("P001", "Ahmed", 25, 1.75, 70.5)
print("Les informations du patient sont :", patient)
print(f"Lidentifiant est {patient[0]}")
print(f"Le nom du patient est {patient[1]}")
print(f"L'âge du patient est {patient[2]}")
print(f"La taille du patient est {patient[3]}")
print(f"Le poids du patient est {patient[4]}")
print("Le nombre d'éléments du tuple est ", len(patient))
for i in range(len(patient)):
    if patient[i] == "Ahmed":
        print("Le nom Ahmed est présent dans le tuple.")
    else: 
        print("Le nom Ahmed n'est pas présent dans le tuple.")
# patient[2] = 29  # This would cause an error since tuples are immutable
