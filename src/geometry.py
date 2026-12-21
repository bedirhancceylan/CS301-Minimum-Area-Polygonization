def orient(a, b, c):
    x1 = b[0] - a[0]
    y1 = b[1] - a[1]

    x2 = c[0] - a[0]
    y2 = c[1] - a[1]

    return x1 * y2 - y1 * x2

def validate_points(points):
    if not isinstance(points, tuple) or len(points) < 3:
        raise ValueError("At least three points are required.")

    n = len(points)

    for i in range(n):
        point = points[i]

        if not isinstance(point, tuple) or len(point) != 2:
            raise ValueError("Invalid point format.")

        if type(point[0]) is not int or type(point[1]) is not int:
            raise ValueError("Coordinates must be integers.")

        for j in range(i):
            if points[i] == points[j]:
                raise ValueError("Duplicate points are not allowed.")

    for i in range(2, n):
        if orient(points[0], points[1], points[i]) != 0:
            return

    raise ValueError("All points are collinear.")

def in_box(point, a, b):
    min_x = min(a[0], b[0])
    max_x = max(a[0], b[0])

    min_y = min(a[1], b[1])
    max_y = max(a[1], b[1])

    return min_x <= point[0] <= max_x and min_y <= point[1] <= max_y

def intervals_overlap(a, b, c, d):
    left = max(min(a, b), min(c, d))
    right = min(max(a, b), max(c, d))

    return left <= right

def segments_intersect(a, b, c, d):
    if not intervals_overlap(a[0], b[0], c[0], d[0]):
        return False

    if not intervals_overlap(a[1], b[1], c[1], d[1]):
        return False

    d1 = orient(a, b, c)
    d2 = orient(a, b, d)
    d3 = orient(c, d, a)
    d4 = orient(c, d, b)

    return d1 * d2 <= 0 and d3 * d4 <= 0

def get_vertices(points, order):
    if order is None:
        return points

    n = len(points)

    if not isinstance(order, tuple) or len(order) != n:
        raise ValueError("Invalid vertex ordering.")

    vertices = []
    visited = [False] * n

    for index in order:
        if type(index) is not int or index < 0 or index >= n:
            raise ValueError("Invalid vertex index.")

        if visited[index]:
            raise ValueError("Repeated vertex index.")

        visited[index] = True
        vertices.append(points[index])

    return vertices

def is_simple(points, order=None):
    vertices = get_vertices(points, order)
    n = len(vertices)

    if n < 3:
        return False

    for i in range(n):
        a = vertices[i]
        b = vertices[(i + 1) % n]
        c = vertices[(i + 2) % n]

        if orient(a, b, c) == 0 and not in_box(b, a, c):
            return False
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            d = vertices[j]
            e = vertices[(j + 1) % n]

            if segments_intersect(a, b, d, e):
                return False
    return True

def area2(points, order=None):
    vertices = get_vertices(points, order)
    n = len(vertices)

    total = 0

    for i in range(n):
        j = (i + 1) % n

        x1, y1 = vertices[i]
        x2, y2 = vertices[j]

        total += x1 * y2 - y1 * x2

    return abs(total)