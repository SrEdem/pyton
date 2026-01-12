import random
x = 0
y = 0
for i in range(20):
    iranyok = ("észak","dél", "kelet" "nyugat")
    irany = random.choice(iranyok)
    if irany == "észak":
        y += 1
    elif irany == "dél":
        y -= 1
    elif irany == "kelet":
        x += 1
    else:
        x -= 1
print (f" {x} {y}")
print(f"tavolsag {abs(x)+abs(y)}")

osszeg = 0
for nap in range (1,11):
    talalt_penz = random.randint(100,500)
    osszeg += talalt_penz
    print(f"{nap}. nap talaltam {talalt_penz} összesen van ennyi pénzem:{osszeg}")
    if osszeg > 2500:
          print("Vehetek egy pizzát")
          osszeg-2500

szokoz = 10
for szorzo in range (1,11):
    print(" "*szokoz, end="")
    print("*"*szorzo*2)
    szokoz-=1




a = 0; e = 0; i = 0; o = 0; u =0
mondat =input("Adj meg egy angol mondatot")
for betu in mondat.lower():
    if betu == "a": a += 1
    if betu == "e": e += 1
    if betu == "i": i += 1
    if betu == "o": o += 1
    if betu == "u": u += 1
    print(a,e,i,o,u)
        

nojogsi = 0
for auto in range(1,16):
    sebbeseg = random.randint(30,100)
    if sebbeseg <50:
            print(f"{auto} Pontos")
    elif sebbeseg <65:
            print(f"{auto} Gyorshajtás - Csekk: 20.000 Ft")
    else:
            print(f"{auto} Durva szabályszegés - Jogosítvány elvétele!")
            nojogsi += 1
print(f"{nojogsi} embernek vették el a jogositványát")


##lehetoseg = 3
##pin = 1234
##tipp = int(input("Adj meg egy számot"))
##for i in range (1,4):
##    if lehetoseg > 0:
##        if tipp == pin:
##            print("Belépés engedélyezve")
##            break
##        else:
##            lehetoseg -= 1
##
##        if lehetoseg == 0:
##            print("Kártya zárolva")
##            break
##

selejt = 0
gyartosor = list()
for i in range (20):
    csoki = random.randint(90,110)
    gyartosor.append(csoki)

for csoki_suly in gyartosor:
    if 94 < csoki_suly >106:
        print(f"{csoki_suly} Selejt")
        selejt+= 1
    else:
        print(f"{csoki_suly} Ok")
print(f"Selejtek_száma {selejt}")



