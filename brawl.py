import random
import time
spelare_hp = 20
fiende_hp = 20
while True:
    fiende_slag = random.randint(5,10)
    spelare_slag = random.randint(5,10)
    if spelare_hp <= 0:
        print("fienden van")
        break
    else:
        fiende_hp -= spelare_slag
        print(f"Pow du skadade fienden {spelare_slag} skada fienden har {fiende_hp}hp ")
        time.sleep(2)
    if fiende_hp <= 0:
        print("spelaren van")
        break
    else:
        spelare_hp -= fiende_slag
        print(f"aj fienden skadade dig {fiende_slag} skada du har {spelare_hp}hp ")
        time.sleep(2)