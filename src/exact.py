from itertools import permutations
from .contract import Solution
from .geometry import validate_points, is_simple, area2

def solve_exact(points):
    validate_points(points)
    n = len(points)
    best_order = None
    best_area2 = None

    for suffix in permutations(range(1, n)):
        order = (0,) + suffix

        if order[1] > order[-1]:
            continue
        vertices = tuple(points[i] for i in order)
        if not is_simple(vertices):
            continue
        current_area2 = area2(vertices)
        if best_area2 is None or current_area2 < best_area2:
            best_order = order
            best_area2 = current_area2
    if best_order is None:
        return None
    return Solution(best_order, best_area2)
