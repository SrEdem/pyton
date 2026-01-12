print("Hajrá Fradi")

import random
kocka1 = random.randint(1,6)
lehetosegek = (1,2,3,4,5,6)
kocka2 = random.choice(lehetosegek)
print(f"Az első kocka értéke {kocka1}")
print(f"A második kocka értéke {kocka2}")
if (kocka2+kocka1)% 2 == 0:
    print("Páros a dobás eredménye")
else:
    print("Páratlan a dobás eredménye")

tipp = input("Fej vagy írás").lower()
oldalak = ("fej, írás")
erme = random.choice(oldalak)
if tipp == erme:
    print("Nyertél")
else: 
    print("Nem nyertél")

jegy = random.randint(1,5)
szoveges = ("Elégtelen","Elégséges","Közepes","Jó","Példás")

print(f"Az osztályzatod {jegy} ({szoveges[jegy-1]})")

mese_szam = random.randint(1,10)
if mese_szam in (3, 7, 9):
    print(f"A véletlen egy meseszámot sodort eléd")
else:
    print("A mesék a gyereknek valók")

allatok = ("kutya","macska","ló","tehén")
valasztas = random.choice(allatok)
if valasztas == "macska" or valasztas =="kutya":
    print(f"{valasztas} háziállat")

szaz = random.randint(1,100) 
if szaz  % 5 == 0:
    print("Oszható a 5el")
elif szaz  % 3 == 0:
    print("Oszható a 3al")
elif szaz  % 3 == 0 and szaz  % 5 == 0:
    print("Oszható a 15el")
else:
    print("Nem oszható a 3al és 5el se")

ho = random.randint(-10, 35)
if 0 > ho:
    print("fagyos")
elif 0 < ho < 15:
    print("hüvös")
elif 16 < ho < 25:
    print("kellemes")
else:
    print("meleg")
