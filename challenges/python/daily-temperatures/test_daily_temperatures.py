import unittest

from daily_temperatures import daily_temperatures


class DailyTemperaturesTests(unittest.TestCase):
    def test_standard_example(self):
        self.assertEqual(
            daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]),
            [1, 1, 4, 2, 1, 1, 0, 0],
        )

    def test_strictly_increasing(self):
        self.assertEqual(daily_temperatures([30, 40, 50, 60]), [1, 1, 1, 0])

    def test_strictly_decreasing(self):
        self.assertEqual(daily_temperatures([90, 80, 70]), [0, 0, 0])

    def test_equal_values_are_not_warmer(self):
        self.assertEqual(daily_temperatures([70, 70, 71]), [2, 1, 0])

    def test_single_value_and_empty_input(self):
        self.assertEqual(daily_temperatures([]), [])
        self.assertEqual(daily_temperatures([70]), [0])

    def test_negative_values(self):
        self.assertEqual(daily_temperatures([-5, -4, -4, 0]), [1, 2, 1, 0])

    def test_input_is_not_modified(self):
        temperatures = [70, 60, 75]
        original = temperatures.copy()
        daily_temperatures(temperatures)
        self.assertEqual(temperatures, original)

    def test_rejects_non_integer_values(self):
        for invalid in ([70, 71.5], [70, "72"], [70, True]):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    daily_temperatures(invalid)


if __name__ == "__main__":
    unittest.main()
