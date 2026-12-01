"""Check the triangle bounds on exact sharp frusta and optional seventeen-edge specimens."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import sys
from zipfile import ZipFile


def sub(a, b):
    return tuple(u-v for u, v in zip(a, b))


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def det(a, b, c):
    return dot(a, cross(b, c))


def height_bound(a):
    return (3*a*a + 2*a + 1) / (4*(a*a + a + 1)**2)


def geometry(vertices, faces):
    six_volume = 0
    first = [0, 0, 0]
    for face in faces:
        if 0 in face:
            continue
        for k in range(1, len(face)-1):
            cell = [vertices[i] for i in (0, face[0], face[k], face[k+1])]
            v = abs(det(*(sub(p, cell[0]) for p in cell[1:])))
            assert v > 0
            six_volume += v
            for j in range(3):
                first[j] += v * sum(p[j] for p in cell)
    return six_volume, tuple(F(m, 4*six_volume) for m in first)


def check_face(vertices, faces, f, six_volume, g, exact_ratio=None):
    base = faces[f]
    a, b, c = (vertices[j] for j in base)
    mass = abs(det(sub(a, g), sub(b, g), sub(c, g))) / six_volume
    slacks = []
    for i in base:
        neighbors = [k for k, other in enumerate(faces) if k != f and set(base)-{i} <= set(other)]
        assert len(neighbors) == 1
        wall = faces[neighbors[0]]
        p, q, r = [vertices[j] for j in wall[:3]]
        n = cross(sub(q, p), sub(r, p))
        slacks.append(dot(n, sub(p, vertices[i])) / dot(n, sub(p, g)))
    assert max(slacks) <= 4 and min(slacks) > 0 and 0 < mass <= F(1,4)
    z = 1 - sum(1/s for s in slacks)
    radicand = 1 - z/mass
    assert radicand >= 0
    assert sum(1/s for s in slacks) + F(9,2)*mass >= F(7,4)
    assert 5*sum(slacks) <= 44+64*mass
    if exact_ratio is not None:
        assert radicand == exact_ratio**3 and mass == height_bound(exact_ratio)
    else:
        lo, hi = F(0), F(1)
        while hi**3 < radicand:
            hi *= 2
        for _ in range(160):
            if height_bound(lo) <= mass:
                break
            mid = (lo+hi)/2
            if mid**3 <= radicand:
                lo = mid
            else:
                hi = mid
        # G is decreasing on the nonnegative line, so this is an exact upper bound.
        assert height_bound(lo) <= mass
    return (z > 0) - (z < 0)


def sharp_examples():
    base = [(0,0,0),(1,0,0),(0,1,0)]
    for a in map(F, ('0', '1/10', '1/2', '1', '2', '7/3', '10')):
        if a == 0:
            points = base + [(3, 4, 2)]
            faces = [[0,1,2],[0,1,3],[1,2,3],[2,0,3]]
        else:
            points = base + [(3+a*x, 4+a*y, 2) for x,y,_ in base]
            faces = [[0,1,2],[3,4,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]]
        vol, g = geometry(points, faces)
        check_face(points, faces, 0, vol, g, a)
    print('PASS sharp bounds on seven rational frusta, including a tetrahedron and an oblique prism.')


def atlas(file):
    with ZipFile(file) as z:
        maps = json.loads(z.read('e17dual_setup.json'))['maps']
        records = json.loads(z.read('affine-atlas.json'))
    counts = [0, 0, 0]
    for rec in records:
        points, faces = rec['points'], maps[rec['map']]
        v, g = geometry(points, faces)
        for k, face in enumerate(faces):
            if len(face) == 3:
                sign = check_face(points, faces, k, v, g)
                counts[1+sign] += 1
    assert len(records) == 556 and sum(counts) == 2307
    print('PASS 2307 physical triangular faces; negative, zero, positive outline tests:', counts)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    sharp_examples()
    if len(sys.argv) == 2:
        atlas(Path(sys.argv[1]))
