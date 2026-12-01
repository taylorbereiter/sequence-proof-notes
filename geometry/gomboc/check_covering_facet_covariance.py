"""Check exact volume moments for intersecting covering facets of convex solids."""
from fractions import Fraction
from itertools import combinations
from zipfile import ZipFile
import json
import sys


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def slack(points, face):
    a, b, c = (points[i] for i in face[:3])
    normal = cross(sub(b, a), sub(c, a))
    vals = [dot(normal, sub(p, a)) for p in points]
    if max(vals) == 0:
        vals = [-z for z in vals]
    assert min(vals) == 0 < max(vals)
    assert {i for i, z in enumerate(vals) if z == 0} == set(face)
    return vals


def supporting_facets(points):
    found = set()
    for a, b, c in combinations(points, 3):
        n = cross(sub(b, a), sub(c, a))
        if not any(n):
            continue
        s = [dot(n, sub(p, a)) for p in points]
        if min(s) == 0 or max(s) == 0:
            found.add(frozenset(i for i, z in enumerate(s) if z == 0))
    return found


def moment_ratio(points, faces, i, j, apex):
    u = slack(points, faces[i])
    v = slack(points, faces[j])
    assert all(a*b == 0 for a, b in zip(u, v))
    mass = first_u = first_v = mixed = square_u = square_v = 0
    for face in faces:
        if apex in face:
            continue
        for k in range(1, len(face)-1):
            ids = (apex, face[0], face[k], face[k+1])
            delta = [sub(points[h], points[apex]) for h in ids[1:]]
            w = abs(dot(delta[0], cross(delta[1], delta[2])))
            assert w > 0
            su, sv = sum(u[h] for h in ids), sum(v[h] for h in ids)
            mass += w
            first_u += w*su
            first_v += w*sv
            mixed += w*(su*sv + sum(u[h]*v[h] for h in ids))
            square_u += w*(su*su + sum(u[h]**2 for h in ids))
            square_v += w*(sv*sv + sum(v[h]**2 for h in ids))
    # E[U]=first_u/(4*mass), E[UV]=mixed/(20*mass).
    # Multiply every covariance by 80*mass^2 to compare correlations exactly.
    cu = 4*mass*square_u - 5*first_u**2
    cv = 4*mass*square_v - 5*first_v**2
    cuv = 4*mass*mixed - 5*first_u*first_v
    assert cu > 0 and cv > 0 and cuv < 0 and 9*cuv**2 >= cu*cv
    assert cu <= 3*first_u**2 and cv <= 3*first_v**2
    return Fraction(4*mass*mixed, 5*first_u*first_v)


def verify(points, faces):
    assert supporting_facets(points) == {frozenset(f) for f in faces}
    pairs = []
    for i, j in combinations(range(len(faces)), 2):
        f, g = set(faces[i]), set(faces[j])
        if not f & g or len(f | g) != len(points):
            continue
        ratios = {moment_ratio(points, faces, i, j, a) for a in range(len(points))}
        assert len(ratios) == 1
        ratio = ratios.pop()
        assert 0 < ratio <= Fraction(4, 5)
        pairs.append((i, j, ratio))
    return pairs


def fixtures():
    tetra = [(0,0,0), (2,0,0), (1,3,0), (2,1,7)]
    faces = list(combinations(range(4), 3))
    assert [r for _, _, r in verify(tetra, faces)] == [Fraction(4,5)]*6
    example = [(0,0,0), (0,1,0), (0,3,5), (1,0,3), (4,0,0)]
    faces = [tuple(sorted(f)) for f in supporting_facets(example)]
    assert all(len(f) == 3 for f in faces)
    pairs = verify(example, faces)
    assert any(r < Fraction(4,5) for _, _, r in pairs)
    print('PASS six tetrahedral equalities and strict five-corner examples.')


def atlas(path):
    with ZipFile(path) as z:
        maps = json.loads(z.read('e17dual_setup.json'))['maps']
        records = json.loads(z.read('affine-atlas.json'))
    assert len(records) == 556
    results = {}
    for row in records:
        faces = maps[row['map']]
        if not any(len(set(f) | set(g)) == 10 and set(f) & set(g)
                   for f, g in combinations(faces, 2)):
            continue
        pairs = verify(row['points'], faces)
        assert len(pairs) == 1
        i, j, ratio = pairs[0]
        assert sorted((len(faces[i]), len(faces[j]))) == [5, 6]
        results[row['map']] = ratio
    assert sorted(results) == [65,66,88,113,114,115,169,170,172,237,283,284,296,307]
    assert max(results.values()) < Fraction(4, 5)
    print('PASS 14 intersecting covers, all ten apex fans per body, atlas IDs:', sorted(results))
    print('Exact fixture range:', min(results.values()), 'to', max(results.values()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    fixtures()
    if len(sys.argv) == 2:
        atlas(sys.argv[1])
