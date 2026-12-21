import random
import unittest
from unittest.mock import patch

from src.generate import generate_points
from src.geometry import validate_points


class GenerateTests(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(generate_points(5, 3, 42), generate_points(5, 3, 42))
        self.assertNotEqual(generate_points(5, 3, 42), generate_points(5, 3, 43))
        before = random.getstate()
        generate_points(5, 3, 42)
        self.assertEqual(before, random.getstate())
    def test_valid_points(self):
        for bound, n in ((1, 3), (1, 9), (3, 5), (4, 20)):
            for seed in range(20):
                points = generate_points(n, bound, seed)
                self.assertIsInstance(points, tuple)
                self.assertEqual(len(points), n)
                self.assertEqual(len(set(points)), n)
                self.assertTrue(all(-bound <= x <= bound and -bound <= y <= bound for x, y in points))
                validate_points(points)
    def test_collinear_repair(self):
        with patch("src.generate.random.Random.sample", return_value=[0, 4, 8]):
            points = generate_points(3, 1, 7)
            self.assertEqual(points, ((-1, -1), (0, 0), (-1, 1)))
            validate_points(points)
        with patch("src.generate.random.Random.sample", return_value=[0, 1, 3]):
            self.assertEqual(generate_points(3, 1, 7), ((-1, -1), (-1, 0), (0, -1)))
    def test_invalid_parameters(self):
        cases = ((2, 1, 0), (10, 1, 0), (3, 0, 0), (3, -1, 0), (3, 1, None), (True, 1, 0), (3, True, 0), (3, 1, False), (3, 10**20, 0))
        for args in cases:
            with self.assertRaises(ValueError):
                generate_points(*args)
    
if __name__ == "__main__":
    unittest.main()