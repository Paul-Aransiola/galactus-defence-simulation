class Entity:
    def __init__(self, name, x, y, energy=100):
        self.name = name
        self.x = x
        self.y = y
        self.energy = energy
        self.active = True

    def move(self, dx, dy, grid):
        if not self.active or self.energy <= 0:
            return False
        nx, ny = (self.x + dx) % grid.width, (self.y + dy) % grid.height
        self.x, self.y = nx, ny
        self.energy -= 1
        return True

    def recharge(self, amount=20):
        self.energy = min(100, self.energy + amount)
        self.active = self.energy > 0
