import unittest
from core.hero import ReedRichards, SueStorm, JohnnyStorm, BenGrimm
from core.grid import Grid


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


if __name__ == "__main__":
    unittest.main()
