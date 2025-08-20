from .entity import Entity


class SilverSurfer(Entity):
    def __init__(self, x, y):
        super().__init__("Silver Surfer", x, y, energy=100)
        self.target_bridge = None
        self.retreating = False

    def select_target(self, bridges):
        # Select the nearest incomplete or undamaged bridge
        incomplete = [b for b in bridges if not b.complete]
        if incomplete:
            self.target_bridge = min(
                incomplete, key=lambda b: abs(b.x - self.x) + abs(b.y - self.y)
            )
        else:
            self.target_bridge = None

    def sabotage(self, bridge):
        if self.energy > 0 and not self.retreating:
            bridge.damage()
            self.energy -= 20
            if self.energy < 20:
                self.retreating = True

    def recover(self):
        if self.energy < 100:
            self.energy += 10
        if self.energy >= 20:
            self.retreating = False
