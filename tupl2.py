resultat = ("ECG001", "Patient A", 78, "Normal")
A = resultat[0]
B = resultat[1]
C = resultat[2]
D = resultat[3]
print(A)
print(B)
print(C)
print(D)
A,B=B,A
NOUVEAU  = (A,C,D)
datemesure = ("2027-06-15", "14:30")
AZER=NOUVEAU  + datemesure
print("Le nouveau tuple est :", AZER)