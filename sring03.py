# Chaînes - Exercice 3 : Analyse d'un texte

phrase = input("Saisissez une phrase du domaine biomédical : ")

print("Majuscules :", phrase.upper())
print("Minuscules :", phrase.lower())
print("Nombre de caractères :", len(phrase))

# Remplacer la ponctuation et les apostrophes par des espaces
texte = phrase
for signe in ".,;:!?'’\"()":
    texte = texte.replace(signe, " ")
mots = texte.split()
print("Nombre de mots :", len(mots))

voyelles = "aeiouyàâéèêëîïôùûü"
nb_voyelles = 0
for caractere in phrase.lower():
    if caractere in voyelles:
        nb_voyelles += 1
print("Nombre de voyelles :", nb_voyelles)

print("Mots :")
for mot in mots:
    print(" -", mot)

if mots:
    print("Mot le plus long :", max(mots, key=len))
else:
    print("Aucun mot saisi")
