# Ensembles - Exercice 1 : Patients de deux services

service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}

# sorted() sert seulement à afficher dans un ordre lisible
print("Service A :", sorted(service_A))
print("Service B :", sorted(service_B))
print("Dans les deux services :", sorted(service_A.intersection(service_B)))
print("Uniquement A :", sorted(service_A.difference(service_B)))
print("Uniquement B :", sorted(service_B.difference(service_A)))
tous_patients = service_A.union(service_B)
print("Au moins un service :", sorted(tous_patients))
print("Nombre de patients distincts :", len(tous_patients))
