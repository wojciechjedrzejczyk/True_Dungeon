from room import Room
from player import Player
from item import Item

jaskinia = Room("Jaskinia", "Jesteś w ciasnej i ciemnej jaskini")
las = Room("Las", "Otacza Cię bardzo gęsty las, masz wrażenie że coś Cię obserwuje")


jaskinia.exits["north"] = las
las.exits["south"] = jaskinia

player = Player("Edmar", jaskinia)

player.go("north")
print(player.current_room.name)
player.go("south")

player.look()
player.show_inventory()
player.inventory.append("kiełbasa")
player.show_inventory()