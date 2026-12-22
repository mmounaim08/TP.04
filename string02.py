# Chaînes - Exercice 2 : Compte rendu biomédical

rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

print(rapport)
print("Nombre de caractères :", len(rapport))  # espaces et sauts de ligne inclus
print("Occurrences de ECG :", rapport.count("ECG"))
print("Contient Normal :", "Normal" in rapport)
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(nouveau_rapport)
print("Lignes :", rapport.splitlines())
