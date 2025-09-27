class Item:
    def __init__(self, name: str, disc: str, weight: float = 1, can_be_taken: bool = True):
        self.name = name
        self.disc = disc
        self.weight = weight
        self.can_be_taken = can_be_taken

    def describe(self):
        return self.disc