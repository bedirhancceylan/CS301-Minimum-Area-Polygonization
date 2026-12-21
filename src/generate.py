import random
import sys

from .geometry import orient


def generate_points(n, bound, seed):
    if type(n) is not int or n < 3:
        raise ValueError("n must be an integer of at least 3.")
    if type(bound) is not int or bound < 1:
        raise ValueError("bound must be a positive integer.")
    if type(seed) is not int:
        raise ValueError("seed must be an integer.")
    side = 2 * bound + 1
    capacity = side * side
    if capacity > sys.maxsize:
        raise ValueError("Grid is too large for sampling.")
    if n > capacity:
        raise ValueError("n exceeds the number of grid points.")
    rng = random.Random(seed)
    indices = rng.sample(range(capacity), n)
    points = []
    for index in indices:
        x = index // side - bound
        y = index % side - bound
        points.append((x, y))
    if all(orient(points[0], points[1], p) == 0 for p in points[2:]):
        corners = ((-bound, -bound), (-bound, bound), (bound, -bound))
        for corner in corners:
            if orient(points[0], points[1], corner) != 0:
                points[-1] = corner
                break
    return tuple(points)