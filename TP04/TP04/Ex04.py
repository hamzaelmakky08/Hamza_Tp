patients = {"P001": {"nom": "Ahmed","age": 25,"temperature": 37.1},
"P002": {"nom": "Sara","age": 30,"temperature": 36.8},
"P003":{"nom": "Youssef", "age": 40,"temperature": 37.5}}
print(patients)
print('le nom du patient "P002":',patients.get("P002").get("nom"))
print('la température du patient "P003":',patients.get("P003").get("temperature") )
patients["P004"]={"",""}
patients["P001"]["age"]=20
for i in range(1,4):
    x="P00"+str(i)
    if patients[x]["temperature"]>37.0:
        print(x)

