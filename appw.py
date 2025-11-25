# class pet:
#     def _innit_(self, name):
#         self.name = name
#         self.hunger = 0
#         self.happiness = 10 
#     def feed(self):
#         self.hunger -= 1
#         print(f"{self.name} has been fed!")
#     def play(self):
#         self.happiness += 1
#         print(f"{self.name} is happy it played with you !!")
#     def check_status(self):
#         print(f"{self.name}'s hunger level: {self.hunger}")
#         print(f"{self.name}'s happiness level: {self.happiness}")
#     def main():
#         pet_name = input("what is your pets name gunna be ?")
#         my_pet = pet(pet_name)
#     while True:
#         action = input("what do you wanna do?? feed, play, check quit")
        
import time
import random
from time import *

class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 100
        self.energy = 100
        self.fun = 100

    def stats(self):
        print("------STATS------")
        print("Hunger:", self.hunger)
        print("Energy:", self.energy)
        print("Fun:", self.fun)
        print("-----------------")

    def play(self):
        print(self.name, "is playing :D")
        self.fun += 15
        self.energy -= 10
        self.hunger -= 5

    def feed(self):
        print("You fed", self.name)
        self.hunger += 20
        self.fun -= 2

    def sleep(self):
        print(self.name, "went to sleep...")
        time.sleep(1)
        self.energy += 25
        self.hunger -= 10

    def decay(self):
        self.hunger -= 1
        self.fun -= 1
        self.energy -= 1

    def alive(self):
        if self.hunger <= 0 or self.energy <= 0 or self.fun <= 0:
            return False
        else:
            return True


print("WELCOME TO THE PET GAME LOL")
petname = input("name your pet: ")
p = Pet(petname)

playing = True

while playing == True:
    p.decay()
    p.stats()
    ans = input("what do u wanna do? play/feed/sleep/stop: ").lower()

    if ans == "play":
        p.play()
    elif ans == "feed":
        p.feed()
    elif ans == "sleep":
        p.sleep()
    elif ans == "stop":
        print("ok bye")
        playing = False
    else:
        print("??? what")

    if not p.alive():
        print(p.name, "has died 💀 game over")
        playing = False


    

