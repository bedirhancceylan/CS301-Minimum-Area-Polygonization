# CS301 — Minimum Area Polygonization
CS301 Algorithms | Fall 2026–2027 | Group 5 | Minimum Area Polygonization


## Current implementation

The current branch contains the shared solution format and geometry helpers, a brute-force exact solver, and a seeded point generator. The heuristic and its experiments are not included here.

## Input and output

Points are a tuple of distinct (x, y) tuples with integer coordinates. At least three points are required, and they must not all be collinear. Invalid inputs raise ValueError.

solve_exact(points) returns Solution(order, area2). The order is a tuple of zero-based indices, with each index used once. The edge from the last index back to the first is implicit. area2 is twice the polygon area and is an integer, so the area is area2 / 2. A defensive None return means no simple polygon was found.

check_shape(points, result) checks the result format only. It does not prove that the polygon is simple or that the area is correct. The geometry module provides the validation, simplicity and area helpers.

For shared use, call validate_points(points) before testing orders. is_simple(points, order) checks whether an ordering forms a simple polygon; area2(points, order) calculates its doubled shoelace area but does not check simplicity. These helpers do not validate the points themselves. The optional order must be a tuple containing every index once. If order is omitted, the points are used in their given order.

## Generator

generate_points(n, bound, seed) returns n distinct integer points in the square [-bound, bound] x [-bound, bound]. n and bound must be valid integers with n >= 3, bound >= 1, and n <= (2 * bound + 1)^2. The grid capacity must be within the platform sampling limit. seed must be an integer. The same parameters and seed reproduce the same result in the same implementation. If the sample is fully collinear, one point is replaced to make the set non-collinear; this repair changes the distribution.

## Running tests

From the repository root, using Python 3:

    python3 -B -m unittest discover -s tests -v

The exact search is factorial in n and is intended for small instances.

## Example

From the repository root in a Python session:

    from src.generate import generate_points
    from src.exact import solve_exact
    points = generate_points(5, 3, 42)
    result = solve_exact(points)
    print(result.order, result.area2 / 2)