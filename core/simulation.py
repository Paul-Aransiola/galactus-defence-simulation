from .grid import Grid, CellType
from .hero import ReedRichards, SueStorm, JohnnyStorm, BenGrimm
from .bridge import Bridge
from .silver_surfer import SilverSurfer
from .galactus import Galactus
import random


class Simulation:
    def __init__(self, width=20, height=20, num_bridges=5):
        self.grid = Grid(width, height)
        self.heroes = [
            ReedRichards(0, 0),
            SueStorm(width - 1, 0),
            JohnnyStorm(0, height - 1),
            BenGrimm(width - 1, height - 1),
        ]
        self.bridges = []
        self.surfer = None
        self.galactus = None
        self.hq = (width // 2, height // 2)
        self.franklin = (random.randint(0, width - 1), random.randint(0, height - 1))
        self.init_grid(num_bridges)
        self.turn = 0
        self.surfer_appears = 5
        self.galactus_appears = 10

    def init_grid(self, num_bridges):
        # Place HQ
        self.grid.set_cell(*self.hq, CellType.HQ)
        # Place Franklin
        self.grid.set_cell(*self.franklin, CellType.HERO)
        # Place bridges
        for _ in range(num_bridges):
            cell = self.grid.random_empty_cell()
            bridge = Bridge(cell.x, cell.y)
            self.bridges.append(bridge)
            self.grid.set_cell(cell.x, cell.y, CellType.BRIDGE, bridge)
        # Place heroes
        for hero in self.heroes:
            self.grid.set_cell(hero.x, hero.y, CellType.HERO, hero)

    def step(self):
        self.turn += 1
        # Heroes act
        for hero in self.heroes:
            if hero.energy > 0:
                # Find nearest damaged/incomplete bridge
                targets = [b for b in self.bridges if b.damaged or not b.complete]
                if targets:
                    target = min(
                        targets, key=lambda b: abs(b.x - hero.x) + abs(b.y - hero.y)
                    )
                    dx = target.x - hero.x
                    dy = target.y - hero.y
                    if abs(dx) > abs(dy):
                        hero.move(1 if dx > 0 else -1, 0, self.grid)
                    elif dy != 0:
                        hero.move(0, 1 if dy > 0 else -1, self.grid)
                    # Repair if on bridge
                    if hero.x == target.x and hero.y == target.y:
                        if hasattr(hero, "repair"):
                            target.repair(20)
                # Recharge if at HQ
                if (hero.x, hero.y) == self.hq:
                    hero.recharge(40)
            self.grid.set_cell(hero.x, hero.y, CellType.HERO, hero)
        # Silver Surfer appears
        if self.turn == self.surfer_appears:
            cell = self.grid.random_empty_cell()
            self.surfer = SilverSurfer(cell.x, cell.y)
            self.grid.set_cell(cell.x, cell.y, CellType.SILVER_SURFER, self.surfer)
        if self.surfer:
            if not self.surfer.retreating:
                self.surfer.select_target(self.bridges)
                if self.surfer.target_bridge:
                    dx = self.surfer.target_bridge.x - self.surfer.x
                    dy = self.surfer.target_bridge.y - self.surfer.y
                    if abs(dx) > abs(dy):
                        self.surfer.move(1 if dx > 0 else -1, 0, self.grid)
                    elif dy != 0:
                        self.surfer.move(0, 1 if dy > 0 else -1, self.grid)
                    # Sabotage if on bridge
                    if (
                        self.surfer.x == self.surfer.target_bridge.x
                        and self.surfer.y == self.surfer.target_bridge.y
                    ):
                        self.surfer.sabotage(self.surfer.target_bridge)
            else:
                self.surfer.recover()
            self.grid.set_cell(
                self.surfer.x, self.surfer.y, CellType.SILVER_SURFER, self.surfer
            )
        # Galactus appears
        if self.turn == self.galactus_appears:
            cell = self.grid.random_empty_cell()
            self.galactus = Galactus(cell.x, cell.y)
            self.grid.set_cell(cell.x, cell.y, CellType.GALACTUS, self.galactus)
        if self.galactus:
            # Move towards largest cluster of bridges or Franklin
            target = self.franklin
            self.galactus.move_towards(*target, self.grid)
            self.galactus.consume(self.grid)
            self.grid.set_cell(
                self.galactus.x, self.galactus.y, CellType.GALACTUS, self.galactus
            )
        # Check win/lose
        if all(b.complete for b in self.bridges):
            return "Mission Success: All bridges complete!"
        if self.galactus and (self.galactus.x, self.galactus.y) == self.franklin:
            return "Mission Failed: Galactus reached Franklin!"
        return "Continue"
