from functools import cmp_to_key
from .contract import Solution
from .geometry import orient, area2

def rotate_points(points, angle):
    rotated = []

    for x, y in points:
        if angle == 0:
            rotated.append((x, y))
        elif angle == 90:
            rotated.append((-y, x))
        elif angle == 180:
            rotated.append((-x, -y))
        elif angle == 270:
            rotated.append((y, -x))
        else:
            raise ValueError("Invalid rotation angle.")

    return tuple(rotated)

def select_pivot(points):
    pivot = 0

    for i in range(1, len(points)):
        if points[i][1] < points[pivot][1]:
            pivot = i

        elif points[i][1] == points[pivot][1]:
            if points[i][0] < points[pivot][0]:
                pivot = i

    return pivot

def polar_sort(points, pivot):
    p = points[pivot]

    def compare(i, j):
        cross = orient(p, points[i], points[j])

        if cross > 0:
            return -1
        elif cross < 0:
            return 1

        dist_i = (points[i][0] - p[0])**2 + (points[i][1] - p[1])**2
        dist_j = (points[j][0] - p[0])**2 + (points[j][1] - p[1])**2

        if dist_i < dist_j:
            return -1
        elif dist_i > dist_j:
            return 1
        else:
            return 0

    indices = []

    for i in range(len(points)):
        if i != pivot:
            indices.append(i)

    indices.sort(key=cmp_to_key(compare))

    return indices

def reverse_last_angle_group(points, pivot, indices):
    p = points[pivot]
    last = indices[-1]
    start = len(indices) - 1

    while start > 0:
        if orient(p, points[indices[start - 1]], points[last]) != 0:
            break

        start -= 1

    return indices[:start] + indices[start:][::-1]

def build_polygon(points, angle):
    rotated = rotate_points(points, angle)

    pivot = select_pivot(rotated)

    indices = polar_sort(rotated, pivot)

    indices = reverse_last_angle_group(rotated, pivot, indices)

    return (pivot,) + tuple(indices)

def validate_heuristic_points(points):
    if not isinstance(points, tuple) or len(points) < 3:
        raise ValueError("At least three points are required.")

    for point in points:
        if not isinstance(point, tuple) or len(point) != 2:
            raise ValueError("Invalid point format.")

        if type(point[0]) is not int or type(point[1]) is not int:
            raise ValueError("Coordinates must be integers.")

    ordered = sorted(points)

    for i in range(1, len(ordered)):
        if ordered[i] == ordered[i - 1]:
            raise ValueError("Duplicate points are not allowed.")

    for i in range(2, len(points)):
        if orient(points[0], points[1], points[i]) != 0:
            return

    raise ValueError("All points are collinear.")

def solve_heuristic(points):
    validate_heuristic_points(points)

    best = None

    for angle in (0, 90, 180, 270):
        order = build_polygon(points, angle)
        current_area2 = area2(points, order)

        if best is None or current_area2 < best.area2:
            best = Solution(order, current_area2)

    return best