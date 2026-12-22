f = [72, 75, 80, 78, 85, 90, 76, 82]
print(f)
f.append(88)
sorted(f)
f.sort(reverse=True)
f.count(80)
for i in range(len(f)):
    if f[i] == 90:
        print("90 est present dans la liste")
        print("les frequences superieures a 80 sont:")
for i in range(len(f)):
    if f[i] > 80:
        print(f[i])
print("la moyenne des frequences est ", sum(f)/len(f))