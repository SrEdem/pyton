import random


dragon_hp = 300
for i in range(5):
    alapsebzes = random.randint(20,100)
    cricital = random.randint(1,5)
    if cricital == 5:
            alapsebzes*2
            print("Critical hit")
    elif cricital ==1:
            alapsebzes = 0
            print("Mellé ütés")
    else:
            alapsebzes = alapsebzes
            print("Alap ütés")
    dragon_hp -= alapsebzes
    print(f"{i+1}. kör és {alapsebzes} sebeztél sárkánynak {dragon_hp} még hátra")
    if dragon_hp <= 0:
        break
        print("Legyőzted")
    else:
        print(f" még él")
    

