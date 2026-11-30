"""Check the numerical margins and finite geometry for the 349/2800 bound.

Run with Python 3. The analytic inverse theorem is used in the manuscript.
"""
from fractions import Fraction
from itertools import combinations
from random import Random


def check_constants():
    delta = Fraction(1, 350)
    min_e = Fraction(1, 32)
    max_e = Fraction(6, 100)
    max_target = Fraction(213, 100)
    max_s = Fraction(107, 2000)
    min_size = 64
    max_ratio = 1 / (1 - delta)
    assert delta < max_s**2
    assert 300 * (1 - max_s) / (2 * (1 + max_ratio)) > min_size
    assert 2 * max_ratio / (1 - max_s) < max_target
    assert delta / (1 - max_s)**2 < max_e**2
    assert min_size >= 2 / min_e

    # K=(3+sqrt(5))/2. Bound the radicand using the upper endpoint.
    k_lower = Fraction(2618, 1000)
    k_upper = Fraction(2619, 1000)
    assert (2 * k_lower - 3)**2 < 5 < (2 * k_upper - 3)**2
    assert Fraction(1131, 100)**2 > 121 + k_upper**2
    assert Fraction(187, 10)**2 < 350
    assert 2 * max_ratio + Fraction(1131, 100) / Fraction(187, 10) < k_lower
    assert max_target + 11 * min_e < k_lower

    # The progression-length multipliers used in the projection are below 2m.
    assert max_target - 1 + 5 * max_e < 2
    assert Fraction(1, 10) + Fraction(1, min_size) < 1 - max_e
    line_coefficient = 2 * (1 - max_e) - Fraction(1, 10) - 10 * max_e**2
    assert line_coefficient == Fraction(1744, 1000)
    assert 2 * line_coefficient - Fraction(3, min_size) > max_target
    assert (1 - delta) / 8 == Fraction(349, 2800)
    assert Fraction(1, 8) - (1 - delta) / 8 == Fraction(1, 2800)
    print("All rational bounds for sizes, projected progressions, and lines passed.")


def metric_square(vertices):
    distances = sorted((x-u)**2 + (y-v)**2
                       for (x, y), (u, v) in combinations(vertices, 2))
    side = distances[0]
    return side > 0 and distances == [side] * 4 + [2 * side] * 2


def count_by_diagonals(points):
    incidences = 0
    for (x, y), (u, v) in combinations(points, 2):
        # Doubled coordinates of the two missing vertices.
        x1, y1 = x + u + y - v, y + v + u - x
        x2, y2 = x + u - y + v, y + v - u + x
        if any(k % 2 for k in (x1, y1, x2, y2)):
            continue
        if (x1//2, y1//2) in points and (x2//2, y2//2) in points:
            incidences += 1
    assert incidences % 2 == 0
    return incidences // 2


def split(points):
    children = (set(), set())
    for x, y in points:
        residue = (x + y) % 2
        u = x - residue
        # The Gaussian quotient ((x-residue)+iy)/(1+i).
        children[residue].add(((u+y)//2, (y-u)//2))
    return children


def check_tree(points):
    n = len(points)
    if n < 2:
        return 0, 0
    first, second = split(points)
    a, b = len(first), len(second)
    squares_a, pairs_a = check_tree(first)
    squares_b, pairs_b = check_tree(second)
    squares = count_by_diagonals(points)
    mixed = squares - squares_a - squares_b
    a0, a1 = map(len, split(first))
    b0, b1 = map(len, split(second))
    assert 0 <= mixed <= min(a0*a1, b0*b1)
    assert 4*mixed <= a*b
    if n >= 300:
        assert 1400*mixed <= 349*a*b
    separated = a*b + pairs_a + pairs_b
    assert 2*separated == n*(n-1)
    assert 8*squares <= n*(n-1)
    assert 2800*squares <= 349*n*(n-1) + 299*n
    return squares, separated


def check_configurations():
    for mask in range(512):
        points = {(i % 3, i // 3) for i in range(9) if mask & (1 << i)}
        brute = sum(metric_square(vertices) for vertices in combinations(points, 4))
        assert check_tree(points)[0] == brute
    for side in (2, 3, 5, 8, 16, 20):
        points = {(x, y) for x in range(side) for y in range(side)}
        assert check_tree(points)[0] == side**2 * (side**2 - 1) // 12
    disk = {(x, y) for x in range(-19, 20) for y in range(-19, 20)
            if x*x + y*y <= 340}
    print(f"Integer disk: {len(disk)} vertices, {check_tree(disk)[0]} squares.")
    disk_order = sorted(disk)
    rng = Random(41738)
    for size in (299, 300, 301, 340, 470):
        for _ in range(3):
            sample = set(rng.sample(disk_order, size))
            square_count, pair_count = check_tree(sample)
            # Dilation by 2 forces empty children at early levels.
            scaled = {(2*x + 17, 2*y - 31) for x, y in sample}
            assert check_tree(scaled) == (square_count, pair_count)
    print("Checked all 512 subsets of a 3-by-3 grid, six full grids,")
    print("and 15 irregular sets of sizes 299 through 470 with their dilations.")


if __name__ == "__main__":
    check_constants()
    check_configurations()
