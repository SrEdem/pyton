import random
##
##veletlen = random.randint(1,20)
##for tipp in range (1,21):
##    if veletlen == tipp:
##        print(f" Talált {tipp}")
##        break
##    else:
##        print(f"Nem talált {tipp}")


osszeg = 0 
veletlen2 = random.randint(10,20)
for i in range(veletlen2):
    szam = random.randint(1,100)
    osszeg += szam
print(f"szamok összege{szam}")
print(f"szamok átlaga{osszeg/veletlen2}")



