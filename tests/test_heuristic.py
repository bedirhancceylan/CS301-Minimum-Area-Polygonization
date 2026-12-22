import unittest
from src.generate import generate_points

from src.heuristic import (
    solve_heuristic,
    rotate_points,
    select_pivot,
    polar_sort,
    reverse_last_angle_group,
    build_polygon
)
from src.contract import check_shape
from src.geometry import is_simple, area2


class HeuristicTests(unittest.TestCase):

    def assert_valid_solution(self, points, result):
        check_shape(points, result)
        self.assertTrue(is_simple(points, result.order))
        self.assertEqual(result.area2, area2(points, result.order))

    def test_triangle(self):
        points = ((0, 0), (3, 0), (0, 2))
        result = solve_heuristic(points)

        self.assert_valid_solution(points, result)
        self.assertEqual(result.area2, 6)

    def test_square(self):
        points = ((0, 0), (2, 0), (2, 2), (0, 2))
        result = solve_heuristic(points)

        self.assert_valid_solution(points, result)
        self.assertEqual(result.area2, 8)

    def test_five_points(self):
        points = ((0, 0), (6, 0), (6, 4), (0, 4), (2, 1))
        result = solve_heuristic(points)

        self.assert_valid_solution(points, result)
        self.assertEqual(result.area2, 32)

    def test_collinear_boundary(self):
        points = ((0, 0), (4, 0), (0, 3), (0, 1))
        result = solve_heuristic(points)

        self.assert_valid_solution(points, result)
        self.assertEqual(result.area2, 12)

    def test_too_few_points(self):
        points = ((0, 0), (2, 0))

        with self.assertRaises(ValueError):
            solve_heuristic(points)

    def test_duplicate_points(self):
        points = ((0, 0), (2, 0), (2, 0))

        with self.assertRaises(ValueError):
            solve_heuristic(points)

    def test_all_collinear(self):
        points = ((0, 0), (2, 0), (4, 0))

        with self.assertRaises(ValueError):
            solve_heuristic(points)

    def test_invalid_point_format(self):
        points = ((0, 0), (2, 0), (0, 2, 3))

        with self.assertRaises(ValueError):
            solve_heuristic(points)

    def test_non_integer_coordinates(self):
        points = ((0, 0), (2.5, 0), (0, 2))

        with self.assertRaises(ValueError):
            solve_heuristic(points)

    def test_invalid_collection(self):
        points = [(0, 0), (2, 0), (0, 2)]

        with self.assertRaises(ValueError):
            solve_heuristic(points)

    def test_rotations(self):
        points = ((3, 2),)

        self.assertEqual(rotate_points(points, 0), ((3, 2),))
        self.assertEqual(rotate_points(points, 90), ((-2, 3),))
        self.assertEqual(rotate_points(points, 180), ((-3, -2),))
        self.assertEqual(rotate_points(points, 270), ((2, -3),))

    def test_pivot_tie(self):
        points = ((4, 0), (0, 0), (1, 2))

        self.assertEqual(select_pivot(points), 1)

    def test_equal_polar_angles(self):
        points = ((0, 0), (4, 0), (0, 3), (0, 1))

        self.assertEqual(polar_sort(points, 0), [1, 3, 2])

    def test_reverse_last_group(self):
        points = ((0, 0), (4, 0), (2, 0), (0, 3), (0, 1))

        indices = polar_sort(points, 0)
        result = reverse_last_angle_group(points, 0, indices)

        self.assertEqual(indices, [2, 1, 4, 3])
        self.assertEqual(result, [2, 1, 3, 4])

    def test_best_update(self):
        points = ((0, 0), (0, 6), (-4, 6), (-4, 0), (-1, 2))

        first_order = build_polygon(points, 0)
        result = solve_heuristic(points)

        self.assertEqual(area2(points, first_order), 42)
        self.assertEqual(result.area2, 32)

    def test_equal_area(self):
        points = ((0, 0), (2, 0), (2, 2), (0, 2))

        result = solve_heuristic(points)

        self.assertEqual(result.order, (0, 1, 2, 3))
        self.assertEqual(result.area2, 8)

    def test_random_inputs(self):
        for n in (3, 5, 10, 25, 50, 100):
            for seed in range(101, 111):
                with self.subTest(n=n, seed=seed):
                    points = generate_points(n, 20, seed)
                    result = solve_heuristic(points)

                    self.assert_valid_solution(points, result)

                    candidate_areas = []

                    for angle in (0, 90, 180, 270):
                        order = build_polygon(points, angle)

                        self.assertTrue(is_simple(points, order))

                        candidate_areas.append(area2(points, order))

                    self.assertEqual(result.area2, min(candidate_areas))