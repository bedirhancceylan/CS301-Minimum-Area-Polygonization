import unittest
from src.geometry import orient, validate_points, segments_intersect, is_simple, area2
from src.contract import Solution, check_shape

class GeometryTests(unittest.TestCase):
    def test_orientation(self):
        self.assertEqual(orient((0,0), (4,0), (2,3)), 12)
        self.assertEqual(orient((0,0), (4,0), (2,-3)), -12)
        self.assertEqual(orient((0,0), (4,0), (2,0)), 0)

    def test_segments(self):
        self.assertTrue(segments_intersect((0,0), (4,4), (0,4), (4,0)))
        self.assertTrue(segments_intersect((0,0), (4,0), (2,0), (5,0)))
        self.assertTrue(segments_intersect((0,0), (2,0), (2,0), (2,2)))
        self.assertFalse(segments_intersect((0,0), (1,0), (2,0), (3,0)))

    def test_small_polygons(self):
        triangle = ((0,0), (3,0), (0,2))
        square = ((0,0), (2,0), (2,2), (0,2))
        self.assertTrue(is_simple(triangle))
        self.assertEqual(area2(triangle), 6)
        self.assertTrue(is_simple(square))
        self.assertEqual(area2(square), 8)
        self.assertTrue(is_simple(square, (0,3,2,1)))
        self.assertEqual(area2(square, (0,3,2,1)), 8)
        self.assertEqual(area2(square, (2,3,0,1)), 8)
        self.assertFalse(is_simple(square, (0,2,1,3)))
    def test_five_points(self):
        points = ((0,0), (6,0), (6,4), (0,4), (2,1))
        self.assertTrue(is_simple(points, (0,1,2,4,3)))
        self.assertEqual(area2(points, (0,1,2,4,3)), 30)
        self.assertTrue(is_simple(points, (0,1,4,2,3)))
        self.assertEqual(area2(points, (0,1,4,2,3)), 32)
        self.assertFalse(is_simple(points, (0,2,3,1,4)))
    def test_collinear_and_touch(self):
        forward = ((0,0), (1,0), (2,0), (2,2), (0,2))
        backward = ((0,0), (2,0), (1,0), (2,2), (0,2))
        touch = ((0,0), (4,0), (4,4), (2,0), (0,4))
        self.assertTrue(is_simple(forward))
        self.assertFalse(is_simple(backward))
        self.assertFalse(is_simple(touch))
    def test_invalid_input(self):
        self.assertRaises(ValueError, validate_points, ((0,0), (1,0)))
        self.assertRaises(ValueError, validate_points, ((0,0), (1,0), (0,0)))
        self.assertRaises(ValueError, validate_points, ((0,0), (1,1), (2,2)))
        self.assertRaises(ValueError, validate_points, ((0,0), (1.0,0), (0,1)))
        self.assertRaises(ValueError, validate_points, ((0,0), (True,0), (0,1)))
        self.assertIsNone(validate_points(((0,0), (1,0), (2,0), (0,1))))
        square = ((0,0), (2,0), (2,2), (0,2))
        self.assertRaises(ValueError, is_simple, square, (0,1,1,3))
        self.assertRaises(ValueError, is_simple, square, (0,1,2,4))
        self.assertRaises(ValueError, is_simple, square, (0,1,2,3,0))
    def test_solution_shape(self):
        points = ((0,0), (2,0), (2,2), (0,2))
        check_shape(points, Solution((0,1,2,3), 8))
        self.assertRaises(ValueError, check_shape, points, Solution((0,1,1,3), 8))
        self.assertRaises(ValueError, check_shape, points, Solution((0,1,2,3,0), 8))
        self.assertRaises(ValueError, check_shape, points, Solution((0,1,2,3), -8))
        