"""Exact cell integration for mixed square windows and the finite boundary bounds."""
from collections import Counter
from fractions import Fraction
from itertools import product


def midpoints(left, bottom):
    """Degree-two triangle quadrature, in coordinates four times the grid."""
    x, y = 4 * left, 4 * bottom
    corners = [(x, y), (x + 4, y), (x + 4, y + 4), (x, y + 4)]
    center = (x + 2, y + 2)
    for a, b in zip(corners, corners[1:] + corners[:1]):
        for p, q in ((a, b), (b, center), (center, a)):
            yield (p[0] + q[0]) // 2, (p[1] + q[1]) // 2


def common_length(centers):
    return max(0, 4 - (max(centers) - min(centers)))


def jitter_law():
    """Joint law of the rounded offsets at the two opposite vertices.

    For fixed displacement (r,s) of the input jitters, the first jitter is
    restricted to one interval on each axis. The four intervals on an axis
    enforce membership in both initial cells and both proposed output cells.
    The overlap lengths are continuous piecewise affine. All break lines are
    horizontal, vertical or diagonal at integer intercepts, so each grid
    quarter-triangle integrates their product exactly by edge midpoints.
    """
    steps = list(product(range(-1, 2), repeat=2))
    weights = Counter()
    for left, bottom in product((-1, 0), repeat=2):
        for r, s in midpoints(left, bottom):
            for (u, v), (j, k) in product(steps, repeat=2):
                lx = common_length((0, -r, 4 * u + s, 4 * j - r + s))
                ly = common_length((0, -s, 4 * v - r, 4 * k - s - r))
                if lx and ly:
                    weights[(u, v), (j, k)] += lx * ly
    # Quadrature in displacement gives 1/12 per sample; lengths were scaled by 4.
    assert sum(weights.values()) == 192
    assert weights[(0, 0), (0, 0)] == 64
    for vertex, axis in product(range(2), repeat=2):
        assert sum(abs(pair[vertex][axis]) * w for pair, w in weights.items()) == 64
    return weights


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def turn(v):
    return -v[1], v[0]


def opposite(p, q):
    rotated = turn((q[0] - p[0], q[1] - p[1]))
    return add(p, rotated), add(q, rotated)


def finite_counts(points, step, weights):
    """Normalize by cell side, keeping the index group for the residue labels."""
    scaled_shifts = {shift: (step * shift[0], step * shift[1])
                     for shift in product(range(-1, 2), repeat=2)}
    jittered = 0
    qualifying = 0
    for p, q in product(points, repeat=2):
        d, e = opposite(p, q)
        qualifying += d in points and e in points
        for (u, v), weight in weights.items():
            if add(d, scaled_shifts[u]) in points and add(e, scaled_shifts[v]) in points:
                jittered += weight
    volume = Fraction(jittered, 192)
    n = len(points)
    boundary = sum(any(add(p, h) not in points for h in scaled_shifts.values())
                   for p in points)
    axial = sum(len(points.symmetric_difference({add(p, h) for p in points}))
                for h in ((step, 0), (0, step)))
    assert qualifying - volume <= 2 * n * boundary - boundary ** 2
    assert qualifying - volume <= Fraction(n * axial, 3)
    # Archimedes' 223/71 < pi gives 81/223 < 1 - 2/pi. All fixtures lie below it.
    assert volume <= Fraction(81, 223) * n * n
    return qualifying, volume


def rectangle_volume(rects):
    """Independent exact calculation by integrating the oriented side vector.

    Rectangular bounds are twice the true geometric coordinates. For a fixed
    side, the permissible first vertices form a rectangle whose two lengths
    are piecewise affine. Break lines again belong to the grid triangulation.
    """
    a, b, e, d = rects
    xmin, xmax = b[0] - a[1], b[1] - a[0]
    ymin, ymax = b[2] - a[3], b[3] - a[2]
    rects8 = [tuple(4 * v for v in rect) for rect in (a, b, e, d)]
    total = 0
    for left, bottom in product(range(xmin, xmax), range(ymin, ymax)):
        for r, s in midpoints(left, bottom):
            shifts = ((0, 0), (r, s), (r - s, s + r), (-s, r))
            lo_x = max(rect[0] - t[0] for rect, t in zip(rects8, shifts))
            hi_x = min(rect[1] - t[0] for rect, t in zip(rects8, shifts))
            lo_y = max(rect[2] - t[1] for rect, t in zip(rects8, shifts))
            hi_y = min(rect[3] - t[1] for rect, t in zip(rects8, shifts))
            total += max(0, hi_x - lo_x) * max(0, hi_y - lo_y)
    # Each triangle has area four in eighth-units; divide by three for its
    # midpoint weights and by 8^4 to convert back to true four-volume.
    return Fraction(4 * total, 3 * 8 ** 4)


def check_rectangular_fibers(weights):
    # Coordinates here are twice the true position. Each label modulo 2 has
    # a different translated rectangular range of cell centers.
    specs = {(0, 0): (-2, 2, 0, 2), (1, 0): (-1, 1, -2, 2),
             (0, 1): (-2, 4, -1, 1), (1, 1): (-1, 3, -1, 3)}
    points = {(x, y) for x0, x1, y0, y1 in specs.values()
              for x in range(x0, x1 + 1, 2) for y in range(y0, y1 + 1, 2)}
    boxes = {g: (x0 - 1, x1 + 1, y0 - 1, y1 + 1)
             for g, (x0, x1, y0, y1) in specs.items()}
    direct = Fraction(0)
    for g, h in product(boxes, repeat=2):
        d, e = opposite(g, h)
        d, e = tuple(v % 2 for v in d), tuple(v % 2 for v in e)
        direct += rectangle_volume((boxes[g], boxes[h], boxes[e], boxes[d]))
    count, jittered = finite_counts(points, 2, weights)
    assert direct == jittered
    print(f"Four unequal rectangular windows: oriented integral {direct}, discrete count {count}.")


def main():
    weights = jitter_law()
    print(f"Joint cell jitter has {len(weights)} positive atoms; each axis moves with probability 1/3.")
    for n in range(1, 8):
        points = set(product(range(n), repeat=2))
        count, volume = finite_counts(points, 1, weights)
        assert volume == Fraction(n ** 4, 3)
        assert count == (n ** 4 + 2 * n ** 2) // 3
    check_rectangular_fibers(weights)
    disk = {(x, y) for x, y in product(range(-4, 5), repeat=2) if x * x + y * y <= 16}
    finite_counts(disk, 1, weights)
    finite_counts(disk - {(-3, 0), (0, 2), (2, -2)}, 2, weights)
    print("Exact square-window values and both boundary defects passed for all fixtures.")


if __name__ == "__main__":
    main()
