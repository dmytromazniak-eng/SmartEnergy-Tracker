import unittest
from calculator import calculate_energy, calculate_cost


class TestCalculator(unittest.TestCase):

    def test_energy(self):
        self.assertAlmostEqual(
            calculate_energy(1000, 2, 30), 60
        )

    def test_cost(self):
        self.assertAlmostEqual(
            calculate_cost(60, 0.30), 18
        )

    def test_zero_consumption(self):
        self.assertEqual(
            calculate_energy(0, 2, 30), 0
        )


if __name__ == "__main__":
    unittest.main()
