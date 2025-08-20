from .entity import Entity


class Hero(Entity):
    def __init__(self, name, x, y, energy=100):
        super().__init__(name, x, y, energy)
        self.abilities = []

    def scan(self, grid, radius=2):
        return grid.neighbors(self.x, self.y, radius)

    def share_energy(self, teammate, amount):
        if self.energy >= amount:
            self.energy -= amount
            teammate.energy = min(100, teammate.energy + amount)


class ReedRichards(Hero):
    def __init__(self, x, y):
        super().__init__("Reed Richards", x, y)
        self.abilities = ["predict_threats"]


class SueStorm(Hero):
    def __init__(self, x, y):
        super().__init__("Sue Storm", x, y)
        self.abilities = ["shield", "hide"]


class JohnnyStorm(Hero):
    def __init__(self, x, y):
        super().__init__("Johnny Storm", x, y)
        self.abilities = ["ranged_attack"]


class BenGrimm(Hero):
    def __init__(self, x, y):
        super().__init__("Ben Grimm", x, y)
        self.abilities = ["repair", "close_combat"]
