from .grid import Grid, CellType
from .hero import ReedRichards, SueStorm, JohnnyStorm, BenGrimm
from .bridge import Bridge
from .silver_surfer import SilverSurfer
from .galactus import Galactus
from .decision import hero_decision, surfer_decision
from .performance_tracker import PerformanceTracker
import random
import time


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
        
        # Initialize performance tracker
        self.tracker = PerformanceTracker()
        self.simulation_started = False
        self.hq = (width // 2, height // 2)
        self.franklin = (random.randint(0, width - 1), random.randint(0, height - 1))
        self.init_grid(num_bridges)
        self.turn = 0
        self.surfer_appears = 5
        self.galactus_appears = 10
        self.public_sentiment = 1.0  # 1.0 = max support, 0.0 = chaos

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
        # Start performance tracking for this step
        step_start_time = self.tracker.start_timer('step_duration')
        
        self.turn += 1
        # Simulate public sentiment: drops if bridges are damaged, rises if bridges are repaired
        n_damaged = sum(1 for b in self.bridges if b.damaged)
        n_complete = sum(1 for b in self.bridges if b.complete)
        if n_damaged > 0:
            self.public_sentiment = max(0.0, self.public_sentiment - 0.05 * n_damaged)
        if n_complete > 0:
            self.public_sentiment = min(1.0, self.public_sentiment + 0.01 * n_complete)
        
        # Track current metrics
        self.tracker.record_turn_metrics(
            turn=self.turn,
            heroes_active=len([h for h in self.heroes if h.energy > 0]),
            bridges_intact=n_complete,
            bridges_damaged=n_damaged,
            public_sentiment=self.public_sentiment
        )
        # Gather threats for AI
        threats = []
        if self.surfer:
            threats.append(self.surfer)
        if self.galactus:
            threats.append(self.galactus)
        # Heroes act with AI
        for hero in self.heroes:
            if hero.energy > 0:
                action = hero_decision(hero, self.grid, self.bridges, threats)
                if action[0] == "move":
                    tx, ty = action[1], action[2]
                    dx = tx - hero.x
                    dy = ty - hero.y
                    if abs(dx) > abs(dy):
                        hero.move(1 if dx > 0 else -1, 0, self.grid)
                    elif dy != 0:
                        hero.move(0, 1 if dy > 0 else -1, self.grid)
                elif action[0] == "wait":
                    pass
                # Repair if on bridge
                for b in self.bridges:
                    if (
                        hero.x == b.x
                        and hero.y == b.y
                        and (b.damaged or not b.complete)
                    ):
                        if hasattr(hero, "repair"):
                            b.repair(20)
                # Recharge if at HQ, recharge amount depends on sentiment
                if (hero.x, hero.y) == self.hq:
                    recharge_amt = int(40 * self.public_sentiment)
                    hero.recharge(recharge_amt)
            self.grid.set_cell(hero.x, hero.y, CellType.HERO, hero)
        # Silver Surfer appears
        if self.turn == self.surfer_appears:
            cell = self.grid.random_empty_cell()
            self.surfer = SilverSurfer(cell.x, cell.y)
            self.grid.set_cell(cell.x, cell.y, CellType.SILVER_SURFER, self.surfer)
        if self.surfer:
            if not self.surfer.retreating:
                action = surfer_decision(self.surfer, self.grid, self.bridges)
                if action[0] == "move":
                    tx, ty = action[1], action[2]
                    dx = tx - self.surfer.x
                    dy = ty - self.surfer.y
                    if abs(dx) > abs(dy):
                        self.surfer.move(1 if dx > 0 else -1, 0, self.grid)
                    elif dy != 0:
                        self.surfer.move(0, 1 if dy > 0 else -1, self.grid)
                    # Sabotage if on bridge
                    for b in self.bridges:
                        if (
                            self.surfer.x == b.x
                            and self.surfer.y == b.y
                            and not b.complete
                        ):
                            self.surfer.sabotage(b)
                elif action[0] == "wait":
                    pass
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
        result = "Continue"
        if all(b.complete for b in self.bridges):
            result = "Mission Success: All bridges complete!"
            self.tracker.save_metrics(f"performance_metrics_success_turn_{self.turn}.json")
        elif self.galactus and (self.galactus.x, self.galactus.y) == self.franklin:
            result = "Mission Failed: Galactus reached Franklin!"
            self.tracker.save_metrics(f"performance_metrics_failure_turn_{self.turn}.json")
        
        # End performance tracking for this step
        self.tracker.end_timer('step_duration', step_start_time)
        
        return result
