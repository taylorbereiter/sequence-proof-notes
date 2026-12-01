"""Exact checks for the centered-asymmetry edge bound and its 17-edge example."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
import json
import sys
from pathlib import Path


def cosine_bounds(x):
    assert 0 <= x <= 2
    upper = sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(7))
    return upper - x**14 / factorial(14), upper


def cosine_power_bounds(n):
    def atan_bounds(x):
        upper = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(9))
        return upper-x**19/19, upper
    # Machin's formula and the alternating arctangent series.
    a, b = atan_bounds(Q(1, 5))
    c, d = atan_bounds(Q(1, 239))
    return (cosine_bounds((16*b-4*c)/n)[0]**n,
            cosine_bounds((16*a-4*d)/n)[1]**n)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[(i+1)%3]*b[(i+2)%3] - a[(i+2)%3]*b[(i+1)%3] for i in range(3))


INNER_SCALE = Q(779, 1000)


def symmetry_center(points, planes, t=INNER_SCALE):
    """Return a center certifying the exclusion, or None. Inputs describe one bounded 3-polytope."""
    bounds = []
    for n, h in planes:
        heights = [dot(n, p) for p in points]
        assert max(heights) == h and min(heights) < h
        bounds.append((n, (h+t*min(heights))/(1+t)))
    # The feasible set lies inside the original bounded polytope. If nonempty
    # it has an extreme point with three independent active plane normals.
    for (a, h), (b, k), (c, l) in combinations(bounds, 3):
        bc, ca, ab = cross(b, c), cross(c, a), cross(a, b)
        det = dot(a, bc)
        if det:
            point = tuple((h*x+k*y+l*z)/det for x, y, z in zip(bc, ca, ab))
            if all(dot(n, point) <= rhs for n, rhs in bounds):
                return point
    return None


def check_hull():
    cube = list(product((-12, 12), repeat=3))
    points = [p for p in cube if p not in ((12, 12, 12), (-12, -12, -12))]
    points += [(9, 12, 12), (12, 9, 12), (12, 12, 9), (-12, -11, Q(-23, 2))]
    faces = {}
    for a, b, c in combinations(points, 3):
        n = cross(minus(b, a), minus(c, a))
        if not any(n):
            continue
        h = dot(n, a)
        offsets = [dot(n, p)-h for p in points]
        if max(offsets) > 0 and min(offsets) < 0:
            continue
        if max(offsets) > 0:
            n, h = tuple(-x for x in n), -h
        assert h > 0
        vertices = frozenset(i for i, v in enumerate(offsets) if v == 0)
        faces[vertices] = n, h
    # Three linearly independent tight planes make each proposed corner extreme.
    for i in range(len(points)):
        incident = [n for face, (n, _) in faces.items() if i in face]
        assert any(dot(x, cross(y,z)) for x,y,z in combinations(incident, 3))
    edges = [pair for pair in combinations(range(len(points)), 2)
             if sum(set(pair) <= face for face in faces) >= 2]
    assert (len(points), len(edges), len(faces)) == (10, 17, 9)
    assert all(max(map(abs, p)) <= 12 for p in points)
    assert all(10*sum(map(abs, n)) <= h for n, h in faces.values())
    planes = list(faces.values())
    center = symmetry_center(points, planes)
    assert center is not None
    t = INNER_SCALE
    reflected = [tuple((1+t)*c-t*x for c, x in zip(center, point)) for point in points]
    assert all(dot(n, point) <= h for n, h in planes for point in reflected)
    assert symmetry_center(points, planes, Q(1)) is None
    print("Exact 17-edge example: 10 corners, 9 faces, inner cube of half-width 10, outer cube of half-width 12.")


def check_table():
    for t, minimum in [(Q(5, 6), 11), (Q(9, 10), 17),
                       (Q(19, 20), 34), (Q(99, 100), 165)]:
        delta = 1-t
        assert ((1-delta)**2 - t**4*(1-delta/t)**2)/4 == delta*t**3
        limit = t**-2 + 1/t - 1
        assert limit*cosine_power_bounds(minimum-1)[1] < 1
        assert limit*cosine_power_bounds(minimum)[0] >= 1
        print(t, "inner linear scale:", 2*minimum-2, "edges required")


def product_cosine_upper(angle, segments):
    """Upper bound on the reciprocal of the minimum required radial growth."""
    x = angle/segments
    if x >= Q(11, 7):  # This turn cannot fit in the proposed acute segments.
        return Q(0)
    return max(Q(0), cosine_bounds(x)[1])**segments


def check_seventeen_crossing():
    s, k = Q(1933, 1000), Q(569, 100)
    pi_low = Q(314159, 100000)
    assert s*product_cosine_upper(pi_low, 7) < 1
    assert s*product_cosine_upper(pi_low+2/s**2, 9) < 1
    assert k > s*s and cosine_bounds(Q(61, 50))[0] > s/k
    growth_limit = s**3/k
    assert growth_limit*product_cosine_upper(Q(3), 18) < 1
    # The nine-corner path has eight endpoints; the other has at most ten.
    for n in range(1, 19):
        m = 20-n
        for thousandths in range(2440, 3000, 5):
            lo, hi = Q(thousandths, 1000), Q(thousandths+5, 1000)
            prefix = product_cosine_upper(lo, n)
            suffix = product_cosine_upper(2*pi_low-hi, m)
            assert growth_limit*prefix < 1 or s*s*prefix*suffix < 1
    transverse = Q(69611, 100000)
    assert (1-k**-2)/2 < transverse**2
    assert s < (2/(1+transverse))**4
    assert INNER_SCALE**-2 + 1/INNER_SCALE-1 < s
    print("17-edge projective crossing: centered asymmetry exceeds 1.933; a 77.9% inner scale excludes this edge count.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_table()
    check_hull()
    check_seventeen_crossing()
    arguments = sys.argv[1:]
    if "--two-path" in arguments:
        from asymmetry_edge_floor import edge_floor
        for t, n in [(Q(5, 6), 12), (Q(9, 10), 22), (Q(19, 20), 47),
                     (Q(9813, 10000), 141), (Q(491, 500), 147), (Q(99, 100), 277)]:
            assert edge_floor(t**-2 + 1/t - 1) == (n, 2*n-2)
            print(t, "inner scale, two-path bound:", 2*n-2, "edges required")
        arguments.remove("--two-path")
    for filename in arguments:
        data = json.loads(Path(filename).read_text(), parse_float=Q)
        vertices = [tuple(map(Q, p)) for p in data["vertices"]]
        planes = [(tuple(map(Q, row[:3])), Q(row[3])) for row in data["planes"]]
        center = symmetry_center(vertices, planes)
        if center is None:
            print(filename, "does not meet the 77.9% exclusion.")
        else:
            print(filename, "meets the 77.9% exclusion, with center", *map(str, center))
