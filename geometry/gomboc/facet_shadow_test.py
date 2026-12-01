"""Certify resting faces using the area of each edge's external projected cap."""
from fractions import Fraction
from collections import Counter
from pathlib import Path
import json
import sys


def turn(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def hull(points):
    points = sorted(set(points))
    if len(points) < 3:
        return points
    def half(order):
        out = []
        for q in order:
            while len(out) >= 2 and turn(out[-2], out[-1], q) <= 0:
                out.pop()
            out.append(q)
        return out
    return half(points)[:-1] + half(reversed(points))[:-1]


def twice_area(polygon):
    return sum(a[0]*b[1]-a[1]*b[0]
               for a, b in zip(polygon, polygon[1:] + polygon[:1]))


def external_cap(shadow, a, b):
    outside = []
    for p, q in zip(shadow, shadow[1:] + shadow[:1]):
        first, second = turn(a, b, p), turn(a, b, q)
        if first <= 0:
            outside.append(p)
        if first * second < 0:
            t = Fraction(first, first-second)
            outside.append(tuple(x+t*(y-x) for x, y in zip(p, q)))
    return twice_area(outside)


def shadow_ratios(points, face):
    p, q, r = [points[i] for i in face[:3]]
    u, v = [tuple(b-a for a, b in zip(p, t)) for t in (q, r)]
    n = tuple(u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3] for i in range(3))
    norm = sum(a*a for a in n)
    drop = max(range(3), key=lambda i: abs(n[i]))
    assert norm
    rows = [sum(a*b for a,b in zip(n, x)) for x in points]
    level = rows[face[0]]
    assert min(rows) != max(rows) and level in (min(rows),max(rows))
    assert {i for i, val in enumerate(rows) if val == level} == set(face)
    flat = [tuple(norm*x[i]-k*n[i] for i in range(3) if i != drop)
            for x, k in zip(points, rows)]
    footprint = hull(flat)
    wall = hull(flat[i] for i in face)
    assert len(wall) == len(face)
    total = twice_area(footprint)
    assert total > 0
    largest = max(external_cap(footprint, a, b)
                  for a, b in zip(wall, wall[1:]+wall[:1]))
    return Fraction(twice_area(wall), total), Fraction(largest, total)


def calibrated_family(d):
    # Triangle 0<=x<=1, 0<=y<=1-x. Subtract a thin wedge below the roof z=x.
    t = Fraction(1, 2) - d
    # Integrals of x*(1-x), x^2*(1-x), (x-t)*(1-x) and x*(x-t)*(1-x).
    s = 1-t
    volume = Fraction(1,6) - d*s**3/6
    moment = Fraction(1,12) - d*(t*s**3/6+s**4/12)
    area_share = 1-s**2
    assert 0 < d < Fraction(1,2) and moment > t*volume
    return area_share, moment/volume


def check_example():
    for d in [Fraction(1,20), Fraction(1,200), Fraction(1,20000)]:
        t = Fraction(1,2)-d
        pts = [(0,0,0),(0,1,0),(1,0,1),(1,0,d*(1-t)),(t,0,0),(t,1-t,0)]
        wall, cap = shadow_ratios(pts, [0,1,5,4])
        target, center = calibrated_family(d)
        assert wall == target and cap == 1-target and center > t
    print('PASS sharpness examples approaching 3/4 from below.')


def check_atlas(folder):
    maps = json.loads((folder/'e17dual_setup.json').read_bytes())['maps']
    examples = json.loads((folder/'one-exception-exact-shapes.json').read_bytes())
    for i, h in [(106,3), (122,4), (186,3)]:
        examples[str(i)] = [h, json.loads((folder/f'one-exception-exact-{i}-{h}.json').read_bytes())]
    assert len(examples) == 25
    by_area, by_cap = Counter(), Counter()
    excluded = []
    for i, (_, pts) in examples.items():
        ratios = [shadow_ratios(pts, f) for f in maps[int(i)]]
        by_area[sum(4*area > 3 for area, _ in ratios)] += 1
        count = sum(4*cap < 1 for _, cap in ratios)
        by_cap[count] += 1
        if count >= 2:
            excluded.append(int(i))
    assert by_area == {0:8, 1:12, 2:5} and by_cap == {0:7, 1:10, 2:6, 3:2}
    assert sorted(excluded) == [104,105,298,300,377,398,468,533]
    print('PASS 25 exact examples and 225 facets. Multiple resting faces certified on', sorted(excluded))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_example()
    if len(sys.argv) == 3 and sys.argv[1] == '--atlas':
        check_atlas(Path(sys.argv[2]))
    elif len(sys.argv) > 1:
        solid = json.loads(Path(sys.argv[1]).read_bytes(), parse_float=Fraction)
        pts = [tuple(map(Fraction, p)) for p in solid['vertices']]
        for i, f in enumerate(solid['faces']):
            area, cap = shadow_ratios(pts, f)
            print(i, str(area), str(cap), 'forced stable' if 4*cap < 1 else 'undecided')
