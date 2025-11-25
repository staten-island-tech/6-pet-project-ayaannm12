class pet:
    def _innit_(self, name):
        self.name = name
        self.hunger = 0
        self.happiness = 10 
    def feed(self):
        self.hunger -= 1
        print(f"{self.name} has been fed!")
    def play(self):
        self.happiness += 1
        print(f"{self.name} is happy it played with you !!")
    def check_status(self):
        print(f"{self.name}'s hunger level: {self.hunger}")
        print(f"{self.name}'s happiness level: {self.happiness}")
    def main():
        pet_name = input("what is your pets name gunna be ?")
        my_pet = pet(pet_name)
    while True:
        action = input("what do you wanna do?? feed, play, check quit")
        


    

