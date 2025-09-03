import unittest
from model.hero import ReedRichards, SueStorm, JohnnyStorm, BenGrimm
from model.grid import Grid


class TestHero(unittest.TestCase):
    def setUp(self):
        self.grid = Grid(20, 20)
        self.reed = ReedRichards(0, 0)
        self.sue = SueStorm(1, 1)
        self.johnny = JohnnyStorm(2, 2)
        self.ben = BenGrimm(3, 3)

    def test_energy_sharing(self):
        self.reed.energy = 100
        self.sue.energy = 50
        self.reed.share_energy(self.sue, 30)
        self.assertEqual(self.reed.energy, 70)
        self.assertEqual(self.sue.energy, 80)

    def test_hero_scan(self):
        # Place a bridge near Reed
        from model.bridge import Bridge

        bridge = Bridge(1, 0)
        self.grid.set_cell(1, 0, "BRIDGE", bridge)
        scanned = self.reed.scan(self.grid, radius=1)
        found = any(cell.cell_type.name == "BRIDGE" for cell in scanned)
        self.assertTrue(found)

    def test_hero_recharge(self):
        self.reed.energy = 0
        self.reed.recharge(50)
        self.assertEqual(self.reed.energy, 50)
        self.assertTrue(self.reed.active)

    def test_hero_no_energy(self):
        self.johnny.energy = 0
        moved = self.johnny.move(1, 0, self.grid)
        self.assertFalse(moved)


if __name__ == "__main__":
    unittest.main()
