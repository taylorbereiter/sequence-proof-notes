"""Exact hulls and volume centroids for the simple-corner displacement theorem."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def determinant(a, b, c):
    return dot(a, cross(b, c))


def face_cycle(points, ids, normal):
    axis = max(range(3), key=lambda i: abs(normal[i]))
    xy = {i: tuple(x for j, x in enumerate(points[i]) if j != axis) for i in ids}

    def half(order):
        chain = []
        for i in order:
            while len(chain) >= 2:
                a, b = minus(xy[chain[-1]], xy[chain[-2]]), minus(xy[i], xy[chain[-2]])
                if a[0]*b[1] - a[1]*b[0] > 0:
                    break
                chain.pop()
            chain.append(i)
        return chain[:-1]

    order = sorted(ids, key=xy.get)
    return half(order) + half(reversed(order))


def geometry(points):
    planes = {}
    for a, b, c in combinations(points, 3):
        normal = cross(minus(b, a), minus(c, a))
        if not any(normal):
            continue
        heights = [dot(normal, minus(p, a)) for p in points]
        if min(heights) < 0 < max(heights):
            continue
        ids = tuple(i for i, h in enumerate(heights) if h == 0)
        planes[ids] = normal
    assert len(planes) >= 4
    interior = tuple(F(sum(column), len(points)) for column in zip(*points))
    edges = set()
    mass = 0
    moment = [0, 0, 0]
    for ids, normal in planes.items():
        face = face_cycle(points, ids, normal)
        edges.update(tuple(sorted(pair)) for pair in zip(face, face[1:] + face[:1]))
        a = points[face[0]]
        for i, j in zip(face[1:], face[2:]):
            simplex = (interior, a, points[i], points[j])
            weight = abs(determinant(*(minus(p, interior) for p in simplex[1:])))
            mass += weight
            for k in range(3):
                moment[k] += weight * sum(p[k] for p in simplex) / 4
    return edges, mass, tuple(x / mass for x in moment)


def check_polytope(points, expected_edges=None):
    edges, mass, center = geometry(points)
    if expected_edges is not None:
        assert len(edges) == expected_edges
        assert len(set(i for pair in edges for i in pair)) == len(points)
    tested = 0
    for i, v in enumerate(points):
        incident = [minus(points[j], v) for edge in edges if i in edge for j in edge if j != i]
        if len(incident) != 3:
            continue
        _, retained_mass, retained_center = geometry(points[:i] + points[i+1:])
        denominator = determinant(*incident)
        assert abs(denominator) == mass - retained_mass
        shift = tuple(4*x for x in minus(retained_center, center))
        barycentric = []
        for k in range(3):
            columns = incident.copy()
            columns[k] = shift
            barycentric.append(determinant(*columns) / denominator)
        assert min(barycentric) >= 0 and sum(barycentric) <= 1
        tested += 1
    assert tested
    return tested


def check_sharp_examples():
    count = 0
    for d in range(2, 6):
        for w in product(range(1, 4), repeat=d):
            L = sum(w)
            cut = [F(1, d+1)]*d
            kept = [F(1+x, d+1) for x in w]
            whole = [(a+(L-1)*b)/L for a,b in zip(cut, kept)]
            shift = [(d+1)*(a-b) for a,b in zip(kept, whole)]
            assert shift == [F(x,L) for x in w] and sum(shift) == 1
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    base = [(0,0), (5,0), (7,3), (3,7), (0,4)]
    top = [(0,0), (5,0), (8,4), (3,7), (0,4)]
    prism = [(x,y,0) for x,y in base] + [(x,y,5) for x,y in top]
    n_prism = check_polytope(prism, expected_edges=17)
    rng = Random(512)
    tests = 0
    axes = [(0,0,0), (4,0,0), (0,4,0), (0,0,4)]
    for _ in range(40):
        extra = {tuple(rng.randint(1,12) for _ in range(3)) for _ in range(5)}
        tests += check_polytope(axes + sorted(p for p in extra if sum(p)>4))
    print(f"Seventeen-edge fixture: {n_prism} simple deletions.")
    print(f"Forty other rational hulls: {tests} simple deletions.")
    print(f"Sharp equality examples in dimensions 2 through 5: {check_sharp_examples()}.")
