"""Exercise the cyclic-face and overhanging-pyramid theorems on exact inputs."""

from fractions import Fraction as Q
from itertools import product


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def difference(a, b):
    return tuple(x - y for x, y in zip(a, b))


def strict_corners(points, pole):
    return {i for i, p in enumerate(points)
            if all(dot(difference(p, pole), difference(q, p)) < 0
                   for j, q in enumerate(points) if i != j)}


def polygon_centroid(rim):
    twice_area = 0
    first = [0, 0]
    for a, b in zip(rim, rim[1:] + rim[:1]):
        cross = a[0] * b[1] - a[1] * b[0]
        twice_area += cross
        for k in range(2):
            first[k] += cross * (a[k] + b[k])
    assert twice_area > 0
    return tuple(Q(x, 3 * twice_area) for x in first)


def check_roofs():
    # The last two bases have a diameter edge and a gap greater than pi.
    rims = [[(5, 0), (3, 4), (0, 5), (-5, 0), (0, -5)],
            [(5, 0), (4, 3), (0, 5), (-5, 0)],
            [(5, 0), (4, 3), (3, 4), (0, 5), (-3, 4)]]
    tested = 0
    for rim in rims:
        assert all(dot(w, w) == 25 for w in rim)
        center = polygon_centroid(rim)
        roof = [(*w, 0) for w in rim]
        # Two separated top vertices at the same height guarantee a nonpyramid.
        for endpoint in (rim[0], rim[2]):
            roof.append((*((c + w) / 2 for c, w in zip(center, endpoint)), 7))
        for index in range(len(roof)):
            for weight in (1, 4, 64):
                weights = [weight if i == index else 1 for i in range(len(roof))]
                pole = tuple(sum(Q(a) * p[k] for a, p in zip(weights, roof)) / sum(weights)
                             for k in range(3))
                planar = strict_corners(rim, pole[:2])
                spatial = strict_corners(roof, pole)
                assert len(planar) >= 2 and planar <= spatial
                tested += 1
    return tested


def check_pyramids():
    rim = [(5, 0), (3, 4), (0, 5), (-5, 0), (0, -5)]
    assert all(dot(w, w) == 25 for w in rim)
    assert all(dot(a, b) >= 0 and a[0]*b[1] - a[1]*b[0] > 0
               for a, b in zip(rim, rim[1:] + rim[:1]))
    g = polygon_centroid(rim)
    assert g != (0, 0) and dot(g, g) < 25 * Q(8, 27)**2
    assert -1 + 3*Q(8, 27) + Q(9, 16)*Q(8, 27)**2 == -Q(5, 81)
    tested = 0
    apex_states = set()
    for x, y, height in product((-39, -3, 0, 4, 29), (-21, -2, 0, 3, 31),
                                (Q(1, 32), Q(1), Q(16))):
        c = ((3*g[0] + x)/4, (3*g[1] + y)/4, height/4)
        pts = [(*w, 0) for w in rim] + [(x, y, height)]
        sinks = strict_corners(pts, c)
        assert len(sinks) >= 2
        apex_states.add(len(rim) in sinks)
        tested += 1
    assert apex_states == {True, False}
    return tested


def check_local_corner():
    # The roof overhangs y=0 only. The opposite corner (2,3,0) is forced.
    rim = ((0, 0), (4, 0), (2, 3))
    for i, a in enumerate(rim):
        assert dot(difference(rim[i-1], a), difference(rim[(i+1) % 3], a)) > 0
    roof = [(*p, 0) for p in rim] + [(1, -2, 4), (3, -1, 4)]
    assert all(3*x >= 2*y and 3*(4-x) >= 2*y for x, y, _ in roof)
    assert any(y < 0 for _, y, _ in roof)
    for weights in product((1, 17), repeat=len(roof)):
        pole = tuple(Q(sum(w*p[k] for w, p in zip(weights, roof)), sum(weights))
                     for k in range(3))
        assert 2 in strict_corners(roof, pole)
    return 2**len(roof)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print(f'Passed {check_roofs()} rational interior-pole roof checks.')
    print(f'Passed {check_pyramids()} exact pyramid centroid and corner checks.')
    print(f'Passed {check_local_corner()} single-overhang triangle checks.')
