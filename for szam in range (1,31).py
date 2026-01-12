for szam in range (1,31):
    if szam % 2 == 0:
        print(f"{szam}paros")
    else:
        print(f"{szam}paratlan")
import random
veletlen = random.randint(1,20)
print(f"A véletlen szám {veletlen}")
print(f"Az osztoi")
for oszto in range(1, veletlen+1):
    if veletlen % oszto == 0:
        print(oszto, end= "  ")

harom = 0; ot = 0; egyikse = 0
for szam in range (1,51):
    if szam % 3 == 0:
        harom += 1
    if szam % 5 == 0:
        ot += 1
    if szam % 3 != 0 and szam %5 != 0:
        egyikse += 1
print(f" Hárommal oszható {harom}")
print(f" 5el oszható {ot}")
print(f" Egyikkel se  oszható {egyikse}")


for szam4 in range (10,26):
    szam_negy = szam4*szam4
    szam_kob = szam4*szam4*szam4
    print(f"Szám{szam4}, Négyzete{szam_negy}, Köbe{szam_kob}")

for csillag in range (1,11):
    print (csillag*"*")


for szam6 in range (5,51):
    if szam6< 10:
        print(f"{szam6} egyjegyü")
    else:
         print(f"{szam6} kétjegyü")

for szam7 in range (50,9, -1):
    
    if szam7 % 7 == 0:
        print ("hetesszam")
    elif szam7 % 2 == 0:
        print ("parosszam")
    else:
        print(f"{szam7}")