import unittest
from itertools import permutations
from unittest.mock import patch
from src.exact import solve_exact
from src.geometry import is_simple, area2
from src.contract import check_shape

class ExactTests(unittest.TestCase):
    def check_result(self, points, expected):
        result = solve_exact(points)
        self.assertIsNotNone(result)
        check_shape(points, result)
        self.assertTrue(is_simple(points, result.order))
        self.assertEqual(result.area2, area2(points, result.order))
        self.assertEqual(result.area2, expected)
    def test_known_optima(self):
        self.check_result(((0,0), (3,0), (0,2)), 6)
        self.check_result(((0,0), (2,0), (2,2), (0,2)), 8)
        self.check_result(((0,0), (6,0), (6,4), (0,4), (2,1)), 30)
        self.check_result(((2,1), (6,4), (0,0), (0,4), (6,0)), 30)
    def test_against_all_orders(self):
        points = ((0,0), (4,0), (5,3), (2,4), (0,3), (2,1))
        areas = []
        for order in permutations(range(len(points))):
            if is_simple(points, order):
                areas.append(area2(points, order))
        self.check_result(points, min(areas))
    def test_invalid_input(self):
        self.assertRaises(ValueError, solve_exact, ((0,0), (1,1), (2,2)))
        self.assertRaises(ValueError, solve_exact, ((0,0), (1,0), (0,0)))
        self.assertRaises(ValueError, solve_exact, ((0,0), (1.0,0), (0,1)))
    def test_no_solution_guard(self):
        points = ((0,0), (3,0), (0,2))
        with patch("src.exact.is_simple", return_value=False):
            self.assertIsNone(solve_exact(points))
            