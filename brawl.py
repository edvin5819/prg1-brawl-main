import random
import time
sköld = 0
fiende_sköld = 0
spelare_hp = 100
fiende_hp = 0
spelare_slag = 10 

spelar_turn = 0
fiende_turn = 0
print ("välkommen till brawl")
karaktär = "Lucky luke"
print ("hej lucky luke du ska besegra dalton bröderna")
while True:
    fiende_karaktär = input ("Börja med att välja din första motståndare [1]Joe [2]William [3]Jack [4]Avarell ").lower()
    if fiende_karaktär == "1" or fiende_karaktär == "joe":
        fiende_karaktär = "Joe"
        fiende_hp = 60
        break
    elif fiende_karaktär == "2" or fiende_karaktär == "william":
        fiende_karaktär = "William"
        fiende_hp = 80
        break
    elif fiende_karaktär == "3" or fiende_karaktär == "jack":
        fiende_karaktär = "Jack"
        fiende_hp = 100
        break
    elif fiende_karaktär == "4" or fiende_karaktär == "avarell":
        fiende_karaktär = "Avarell"
        fiende_hp = 120
        break
    else:
        print("du måsta välja en av karaktärerna")
while spelare_hp > 0 and fiende_hp > 0:
    fiende_turn += 1
    spelar_turn += 1
        
    fiende_attak = random.randint(1,3)
    if fiende_attak == 1:
        fiende_attak = "sköt"
        fiende_slag = 15 
    if fiende_attak == 2:
        fiende_attak = "slog"
        fiende_slag = 8
    if fiende_attak == 3:
        fiende_attak = "blockerade"
        fiende_slag = 0
        fiende_sköld = 10
    
    while spelar_turn > 0 and spelare_hp > 0:
        slag = input("vill du attakera[a] eller skydda[s]")
        if slag.lower() == "s" or slag.lower() == "skydda":
            sköld = 10
            spelar_turn -= 1
            print ("du är nu skyddad")
        elif slag.lower() == "a" or slag.lower() == "attakera":
            spelare_attak = random.randint(1,2)
            if spelare_attak == 1:
                spelare_attak = "sköt"
                spelare_slag = 15 
            elif spelare_attak == 2:
                spelare_attak = "slog"
                spelare_slag = 8
            sköld = 0
            if fiende_attak == "blockerade":
                fiende_turn -= 1
                if fiende_sköld - spelare_slag > 0:
                    print(f"fienden blockade ditt {spelare_attak}") 
                    break
                else:
                    spelare_slag = spelare_slag - fiende_sköld
                    fiende_hp -= spelare_slag
                    print (f"{fiende_karaktär} försökte blocka men du skadade honom ändå {spelare_slag} och har nu {fiende_hp}hp kvar")
                    spelar_turn -= 1
            else:
                fiende_hp -= spelare_slag
                print (f"du {spelare_attak} {fiende_karaktär} så han har {fiende_hp}hp kvar")
                spelar_turn -= 1
        else:
            slag = input("du måste välja skydda[s] eller attakera[a]")
    while fiende_turn > 0 and spelare_hp > 0:
        if fiende_attak == "blockerade":
            break
        elif fiende_slag - sköld > 0:
            skada = fiende_slag - sköld
            spelare_hp -= skada 
            print (f"{fiende_karaktär} {fiende_attak} dig så du har {spelare_hp}hp kvar")
            fiende_turn -= 1
            time.sleep(1)
        else:
            print(f"din sköld blockade hans {fiende_attak} så du har {spelare_hp}hp kvar")
            fiende_turn -= 1
            time.sleep(1)
    