from collections import namedtuple

Solution = namedtuple("Solution", ["order", "area2"])


def check_shape(points, result):
    if not isinstance(points, tuple) or len(points) < 3:
        raise ValueError("Invalid point collection.")

    if not isinstance(result, Solution):
        raise ValueError("Invalid solution format.")

    n = len(points)
    order = result.order

    if not isinstance(order, tuple) or len(order) != n:
        raise ValueError("Invalid number of vertices.")

    visited = [False] * n

    for index in order:
        if type(index) is not int or index < 0 or index >= n:
            raise ValueError("Invalid vertex index.")

        if visited[index]:
            raise ValueError("Repeated vertex index.")

        visited[index] = True

    if type(result.area2) is not int or result.area2 <= 0:
        raise ValueError("Invalid doubled area.")
    