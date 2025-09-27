from room import Room
from item import Item

class Player:
    def __init__(self, name: str, starting_room = Room):
        self.name = name
        self.current_room = starting_room
        self.inventory = []

    def go(self, direction: str):
        if direction in self.current_room.exits:
            self.current_room = self.current_room.exits[direction]
            print(f"Przeszedłeś do: {self.current_room.name}")
            print(self.current_room.room_disc)
        else:
            print("Nie możesz iść w tym kierunku.")

    def look(self):
        print(self.current_room.room_disc)
        print(f"Znajdują się tu wyjścia: {', '.join(self.current_room.exits.keys())}")

    def show_inventory(self):
        if not self.inventory:
            print("Nie posiadasz niczego")
        else:
            print(f"Masz przy sobie: {', '.join(self.inventory)}")

    def take(self):
         pass