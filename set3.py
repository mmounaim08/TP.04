# Ensembles - Exercice 3 : Compétences techniques

groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}

print("Compétences communes :", groupe_A & groupe_B)
print("Propres au groupe A :", groupe_A - groupe_B)
print("Propres au groupe B :", groupe_B - groupe_A)
print("Toutes les compétences :", groupe_A | groupe_B)
print("A possède toutes les compétences de B :", groupe_A.issuperset(groupe_B))
