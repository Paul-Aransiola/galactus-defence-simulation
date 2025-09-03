from .entity import Entity


class Galactus(Entity):
    def __init__(self, x, y):
        super().__init__("Galactus", x, y, energy=999)
        self.destruction_zone = []

    def move_towards(self, target_x, target_y, grid):
        # Move one step towards the target (cluster or Franklin)
        dx = target_x - self.x
        dy = target_y - self.y
        if abs(dx) > abs(dy):
            self.x = (self.x + (1 if dx > 0 else -1)) % grid.width
        else:
            self.y = (self.y + (1 if dy > 0 else -1)) % grid.height

    def consume(self, grid):
        # Remove any entity in the current cell
        cell = grid.get_cell(self.x, self.y)
        cell.entity = None
        cell.cell_type = None
        self.destruction_zone.append((self.x, self.y))
