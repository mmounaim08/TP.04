

appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)

print("Les tuples sont identiques :", appareil_1 == appareil_2)
for a, b in zip(appareil_1, appareil_2):
    print(f"Appareil 1 : {a} | Appareil 2 : {b} | Écart : {b - a}")

toutes = appareil_1 + appareil_2
print("Toutes les mesures :", toutes)

print("Appareil 1 :", appareil_1)
print("Appareil 2 :", appareil_2)

moyenne_1 = sum(appareil_1) / len(appareil_1)
moyenne_2 = sum(appareil_2) / len(appareil_2)
print("Moyenne appareil 1 :", moyenne_1)
print("Moyenne appareil 2 :", moyenne_2)

if moyenne_1 > moyenne_2:
    print("L'appareil 1 a la moyenne la plus élevée")
elif moyenne_2 > moyenne_1:
    print("L'appareil 2 a la moyenne la plus élevée")
else:
    print("Les deux moyennes sont égales")
