# Dictionnaires - Exercice 3 : Constantes vitales

constantes = {"temperature": 37.2, "frequence_cardiaque": 78,
              "frequence_respiratoire": 16, "saturation_oxygene": 98}

print(constantes)
print("Température :", constantes["temperature"])
constantes["frequence_cardiaque"] = 82
constantes["pression_arterielle"] = "120/80"  # texte : exclu de la moyenne
for cle, valeur in constantes.items():
    print(cle, ":", valeur)

valeurs_numeriques = [v for v in constantes.values() if isinstance(v, (int, float))]
moyenne = sum(valeurs_numeriques) / len(valeurs_numeriques)
print("Moyenne des valeurs numériques :", round(moyenne, 2))
noms = list(constantes.keys())
print("Noms des constantes :", noms)
