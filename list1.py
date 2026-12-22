T = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(T)
print(f"la premiere temperature est {T[0]}, et la derniere temperature est {T[-1]}")
print(f"la temperature enregestree a la troisieme heures est {T[2]}")
T.append(37.2)
T[3]=37.0
T.remove(38.2)
print("le nombres de temperatures enregistrees est ", len(T))
print(f"la temperature moyenne est {sum(T)/len(T)}")
print(f"la temperature maximale est {max(T)} et la temperature minimale est {min(T)}")
for i in range(len(T)):
    if T[i] > 37.5:
        print(f"la temperature {T[i]} est superieure a 37.5")