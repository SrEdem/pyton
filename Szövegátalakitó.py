import random
##
##szoveg = input("Adj meg egy mondatot").lower()
##ujszoveg = ""
##for karakter in szoveg:
##    if karakter == "a": ujszoveg += "4"
##    elif karakter == "e": ujszoveg += "3"
##    elif karakter == "i" or  karakter == "í":  ujszoveg += "1"
##    elif karakter == "o": ujszoveg += "0"
##    else: ujszoveg += karakter
##print(ujszoveg)
##
##prim = True
##szam = int(input("Adj meg egy egész számot"))
##if szam <2 
szamlalo = 0
for perc in range (1,13):
    pulzus = random.randint(110,190)
    if pulzus < 140:
        zona = "Bemelegitő zóna"
    elif 140 <= pulzus <= 165:
        zona = "Zsírégető zóna"
    else:
        szamlalo += 1
        zona = "Anaero zóna"
    
    print(f"{perc}. percben {pulzus} bpm {zona}")
print(f"veszélyes zónába léptél {szamlalo} alkolommal")
