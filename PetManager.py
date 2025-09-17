from typing import List
import Pet


class PetManager:
    def __init__(self,pets:List[Pet]):
        self.pets = pets
        self.next_id = 0
    def add_pet(self,name:str):
        self.pets.append(Pet.Pet(name))
    def delete_pet(self,id_pet:int):
        del self.pets[id_pet]
    def get_pet_by_id(self,id_pet:int):
        print(self.pets[id_pet])
    def list_pets(self):
        for pet in self.pets:
            print(pet)
    def tick_all(self):
        for pet in self.pets:
            pet.time_tick()
    def flag_pet(self,id_pet:int):
        for pet in self.pets:
            if(id_pet == pet.id):
                pet.flag = True
