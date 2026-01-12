import random


enpont = 0
szgpont = 0
for i in range(5):
    entipp = input("Kő, papir vagy ollo").lower()
    szgtipp  = random.choice(("Kő", "papir", "ollo"))
    if entipp == szgtipp:
        print(f"Mindkettőtök tippje az {entipp}")
    elif entipp == "kő" and szgtipp == "ollo" or \
             entipp == "ollo" and szgtipp == "papir" or \
             entipp == "papír" and szgtipp == "kő":
            print("Megnyerted a kört")
            enpont += 1
    else:
        print("Elveszetted a kört")
        szgpont += 1
if enpont > szgpont:
    print("nyertél")
elif enpont < szgpont:
    print("vesztettél")
else:
    print("Döntetlen")
