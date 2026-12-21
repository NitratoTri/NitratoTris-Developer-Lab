import unittest

from rotting_oranges import minutes_to_rot


class RottingOrangesTests(unittest.TestCase):
    def test_standard_example(self):
        self.assertEqual(
            minutes_to_rot([[2, 1, 1], [1, 1, 0], [0, 1, 1]]),
            4,
        )

    def test_fresh_orange_is_unreachable(self):
        self.assertEqual(minutes_to_rot([[2, 0, 1]]), -1)

    def test_no_fresh_oranges(self):
        self.assertEqual(minutes_to_rot([[0, 2], [0, 0]]), 0)
        self.assertEqual(minutes_to_rot([[0, 0], [0, 0]]), 0)

    def test_multiple_initial_sources_spread_in_parallel(self):
        self.assertEqual(minutes_to_rot([[2, 1, 1, 2]]), 1)

    def test_single_fresh_orange_next_to_rotten(self):
        self.assertEqual(minutes_to_rot([[2, 1]]), 1)

    def test_empty_grid_and_zero_columns(self):
        self.assertEqual(minutes_to_rot([]), 0)
        self.assertEqual(minutes_to_rot([[], []]), 0)

    def test_input_is_not_modified(self):
        grid = [[2, 1], [1, 1]]
        original = [row.copy() for row in grid]
        minutes_to_rot(grid)
        self.assertEqual(grid, original)

    def test_rejects_non_rectangular_grid(self):
        with self.assertRaises(ValueError):
            minutes_to_rot([[2, 1], [1]])

    def test_rejects_invalid_cell(self):
        with self.assertRaises(ValueError):
            minutes_to_rot([[2, 3]])


if __name__ == "__main__":
    unittest.main()
