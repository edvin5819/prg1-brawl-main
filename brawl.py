import random
import time
spelare_hp = 100
fiende_hp = 100
spelare_slag = 10
spelar_turn = 0
fiende_turn = 0
print ("välkommen till brawl")
karaktär = "Lucky luke"
print ("hej lucky luke du ska besegra dalton bröderna")
fiende_karaktär = input ("Börja med att välja din första motståndare [1]Joe [2]William [3]Jack [4]Avarell ").lower()
fiende_karaktär = fiende_karaktär
if fiende_karaktär == "1" or fiende_karaktär == "joe":
    fiende_slag = 5
    fiende_karaktär = "Joe"
if fiende_karaktär == "2" or fiende_karaktär == "william":
    fiende_slag = 10
    fiende_karaktär = "William"
if fiende_karaktär == "3" or fiende_karaktär == "jack":
    fiende_slag = 10
    fiende_karaktär = "Jack"
if fiende_karaktär == "4" or fiende_karaktär == "avarell":
    fiende_slag = 10
    fiende_karaktär = "Avarell"
while spelare_hp > 0 and fiende_hp > 0:
    fiende_turn += 1
    spelar_turn += 1
    while spelar_turn > 0 and spelare_hp > 0:
        fiende_hp -= spelare_slag
        print (f"{fiende_karaktär} har {fiende_hp}hp kvar")
        spelar_turn -= 1
        time.sleep(1)
    while fiende_turn > 0 and fiende_hp > 0:
        spelare_hp -= fiende_slag
        print(f"{karaktär} har {spelare_hp}hp kvar")
        fiende_turn -= 1
        time.sleep(1)


    
   