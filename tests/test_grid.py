import unittest
from model.grid import Grid, CellType


class TestGrid(unittest.TestCase):
    def test_wraparound(self):
        grid = Grid(20, 20)
        cell = grid.get_cell(-1, -1)
        self.assertEqual(cell.x, 19)
        self.assertEqual(cell.y, 19)

    def test_random_empty_cell(self):
        grid = Grid(5, 5)
        cell = grid.random_empty_cell()
        self.assertIsNotNone(cell)
        self.assertEqual(cell.cell_type, CellType.EMPTY)


if __name__ == "__main__":
    unittest.main()
