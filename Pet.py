import time

import Food


class Pet:
    def __init__(self,name):
        age = 0
        self.id =+ 1
        self.name = name
        self.age = age
        self.hunger = 100
        self.happiness = 100
        self.health = 100
        self.alive = True
        self.last_action_time = 0
        self.flag = False
    def __str__(self):
        return f"Имя - {self.name}, возраст - {self.age}, уровень голода - {self.hunger}/100, уровень здоровья - {self.health}/100,уровень счастья - {self.happiness}/100, жив ли питомец - {self.alive}"
    def status(self):
        return self
    def feed(self,food:Food):
        self.hunger -= food.nutrition
        self.health += food.health_effect
        self.happiness += food.happiness_effect
    def play(self,duration:int = 1):
        self.happiness += 5 * duration
        self.hunger += 10 * duration
        if(self.hunger > 70):
            self.health -= 5
    def heal(self):
        self.health += 20
        self.happiness -= 5
    def time_tick(self):
        while True:
            self.hunger += 5
            self.happiness -= 2
            if(self.hunger >= 80):
                self.health -= 5
            if(self.happiness <= 10):
                self.health -= 2
            if(self.health <= 0):
                self.alive = False
            if(self.last_action_time == 24):
                self.age += 1
                self.last_action_time = 0
            self.last_action_time += 1
            time.sleep(100)
    def check_alive(self):
        if(self.alive == False or self.hunger >= 100 and self.happiness <= 0):
            print(f"Питомец умер, он прожил {self.age} дней")





