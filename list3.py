equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print("Liste des équipements médicaux :", equip)
equip.append("Défibrillateur")
equip.remove("Scanner")
for i in range(len(equip)):
    if equip[i] == "ECG":
        print("L'équipement ECG est présent dans la liste.")
    else:
        print("L'équipement ECG n'est pas présent dans la liste.") 
print("les equipements dont le nom contient plus de 8 caracteres sont:")         
for i in range(len(equip)):
    if len(equip[i]) > 8 :
        print([i])
print("le nombre d'equipements medicaux est ", len(equip))    
A = equip.copy()
print("les deux listes des equipements medicaux sont : ", equip , A)



