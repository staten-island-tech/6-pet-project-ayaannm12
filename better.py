import time
import random

class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 100
        self.energy = 100
        self.fun = 100
        self.day = 1

    def stats(self):
        print("---- dAY", self.day, "----")  # bad caps
        print("Hunger:", self.hunger)
        print("Enerjee:", self.energy)  # spelling mistake 1
        print("Fun:", self.fun)
        print("------------------")

    def clamp(self):
        if self.hunger > 100: self.hunger = 100
        if self.energy > 100: self.energy = 100
        if self.fun > 100: self.fun = 100
        if self.hunger < 0: self.hunger = 0
        if self.energy < 0: self.energy = 0
        if self.fun < 0: self.fun = 0

    def play(self):
        print(self.name, "is plaing now")  # spelling mistake 2
        self.fun += random.randint(5, 20)
        self.energy -= random.randint(5, 15)
        self.hunger -= random.randint(5, 12)
        self.clamp()

    def feed(self):
        print("u fed", self.name, "lol")  # bad grammar
        self.hunger += random.randint(10, 25)
        self.fun -= random.randint(0, 5)
        self.energy -= random.randint(0, 3)
        self.clamp()

    def sleep(self):
        print(self.name, "is sleping")  # spelling mistake 3
        time.sleep(1)
        self.energy += random.randint(15, 35)
        self.hunger -= random.randint(5, 15)
        self.fun -= random.randint(0, 3)
        self.clamp()

    def decay(self):
        self.hunger -= random.randint(0, 4)
        self.fun -= random.randint(0, 4)
        self.energy -= random.randint(0, 4)
        self.clamp()

    def alive(self):
        if self.hunger <= 0 or self.energy <= 0 or self.fun <= 0:
            return False
        return True


print("welcom to the pet game")  # spelling mistake 4
petname = input("Name ur pEt: ")  # random capital letter
p = Pet(petname)

playing = True

while playing == True:
    p.decay()
    p.stats()

    act = input("wat u wana do? play/feed/sleep/stop: ").lower()  # spelling mistake 5

    if act == "play":
        p.play()
    elif act == "feed":
        p.feed()
    elif act == "sleep":
        p.sleep()
    elif act == "stop":
        print("ok bye for noww")  # spelling mistake 6
        playing = False
        break
    else:
        print("idk wat u typed")

    p.day += 1

    if not p.alive():
        print(p.name, "is not alive no more")
        playing = False

# note for future self, test it again and if its 100% done show it to wHalen.