from .entity import Entity


class Bridge(Entity):
    def __init__(self, x, y):
        super().__init__("Bridge", x, y, energy=100)
        self.damaged = False
        self.complete = False

    def damage(self):
        self.damaged = True
        self.energy = max(0, self.energy - 30)
        self.complete = False

    def repair(self, amount=20):
        if self.damaged:
            self.energy = min(100, self.energy + amount)
            if self.energy == 100:
                self.damaged = False
                self.complete = True
