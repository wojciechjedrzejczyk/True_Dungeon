class Room:
    def __init__(self, name: str, room_disc: str, id = None):
        self.id = id
        self.name = name
        self.room_disc = room_disc
        self.exits = {}
