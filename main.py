from typing import List
import Pet
from PetManager import PetManager

command = int(input('Команды:\n1)Создать питомца\n2)Выбрать активного питомца\n3)Показать список питомцев\n4)Показать статус активного питомца\n5)Кормить питомца\n6)Играть с питомцем\n7)Лечить питомца\n8)Сделать шаг времени (tick) для всех питомцев\n9)Удалить питомца\n0)Выход\nВведите команду: '))
pets = List[Pet]
pets_manager = PetManager(pets)
while True:
    if(command == 1):
        pets_manager.add_pet(input("Введите имя питомца: "))
    elif(command == 2):

    elif (command == 3):
    elif (command == 4):
    elif (command == 5):
    elif (command == 6):
    elif (command == 7):
    elif (command == 8):
    elif (command == 9):
    elif (command == 0):