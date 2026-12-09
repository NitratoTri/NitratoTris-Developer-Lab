import unittest

from number_of_islands import count_islands


class NumberOfIslandsTests(unittest.TestCase):
    def test_standard_example(self):
        grid = [
            ["1", "1", "1", "1", "0"],
            ["1", "1", "0", "1", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
        ]
        self.assertEqual(count_islands(grid), 1)

    def test_multiple_islands(self):
        grid = [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]
        self.assertEqual(count_islands(grid), 3)

    def test_diagonal_cells_are_not_connected(self):
        self.assertEqual(count_islands([["1", "0"], ["0", "1"]]), 2)

    def test_all_water(self):
        self.assertEqual(count_islands([["0", "0"], ["0", "0"]]), 0)

    def test_all_land_is_one_island(self):
        self.assertEqual(count_islands([["1", "1"], ["1", "1"]]), 1)

    def test_empty_grid_and_zero_columns(self):
        self.assertEqual(count_islands([]), 0)
        self.assertEqual(count_islands([[], []]), 0)

    def test_input_is_not_modified(self):
        grid = [["1", "0"], ["0", "1"]]
        original = [row.copy() for row in grid]
        count_islands(grid)
        self.assertEqual(grid, original)

    def test_rejects_jagged_grid(self):
        with self.assertRaises(ValueError):
            count_islands([["1"], ["1", "0"]])

    def test_rejects_invalid_cell(self):
        with self.assertRaises(ValueError):
            count_islands([["1", "x"]])


if __name__ == "__main__":
    unittest.main()
