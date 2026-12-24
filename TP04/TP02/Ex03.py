a1 = (72, 75, 78, 80)
a2 = (74, 76, 79, 82) 
m1= sum(a1)/len(a1)
m2= sum(a2)/len(a2)
if a1==a2 :
    print("les deux tuples sont égaux")
elif a1<a2:
    print("a2 est superieur ")
elif a2<a1:
   print("a1 est superieur ")     
a3 = a1 + a2
print(" les mesures de l'appareil 1 : ", a1)
print(" les mesures de l'appareil 2 : ", a2)
print ("la moyenne de l' appareil 1:", sum(a1)/len(a1))
print ("la moyenne de l' appareil 2:", sum(a2)/len(a2))
if m1 == m2 :
    print("les deux tuples sont égaux")
elif m1<m2:
    print("appareil 2 possède la moyenne la plus élevée ")
elif m2<m1:
   print("appareil 1 possède la moyenne la plus élevée ") 

   