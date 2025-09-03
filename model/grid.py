from enum import Enum
import random


class CellType(Enum):
    EMPTY = 0
    BRIDGE = 1
    HERO = 2
    SILVER_SURFER = 3
    GALACTUS = 4
    HQ = 5


class Cell:
    def __init__(self, x, y, cell_type=CellType.EMPTY, entity=None):
        self.x = x
        self.y = y
        self.cell_type = cell_type
        self.entity = entity


class Grid:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.cells = [[Cell(x, y) for y in range(height)] for x in range(width)]

    def get_cell(self, x, y):
        return self.cells[x % self.width][y % self.height]

    def set_cell(self, x, y, cell_type, entity=None):
        cell = self.get_cell(x, y)
        if isinstance(cell_type, str):
            cell_type = CellType[cell_type]
        cell.cell_type = cell_type
        cell.entity = entity

    def neighbors(self, x, y, radius=1):
        result = []
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = (x + dx) % self.width, (y + dy) % self.height
                result.append(self.get_cell(nx, ny))
        return result

    def random_empty_cell(self):
        empties = [
            cell
            for row in self.cells
            for cell in row
            if cell.cell_type == CellType.EMPTY
        ]
        return random.choice(empties) if empties else None
