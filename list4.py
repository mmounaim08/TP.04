A = [36.8, 37.2, 37.0, 36.9]
B = [37.1, 38.0, 37.5, 37.3]
c = A + B
print("La liste combinée est :", c)
print("La valeur maximale de c est :", max(c))
print("La valeur minimale de c est :", min(c))
for i in range(len(c)):
    if c[i] > 37.5:
        print(f"La température {c[i]} est supérieure à 37.5")
c.sort()
print("Les mesures des deux patients triées par ordre croissant sont :", sorted(c))