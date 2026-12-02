"""Replay the canonical projective frames and corner-volume tests in the 549-layout atlas."""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from math import prod
from pathlib import Path
from zipfile import ZipFile
import json
import sys


def difference(a, b):
    return tuple(x - y for x, y in zip(a, b))


def det(a, b, c):
    return (a[0] * (b[1]*c[2] - b[2]*c[1])
            + a[1] * (b[2]*c[0] - b[0]*c[2])
            + a[2] * (b[0]*c[1] - b[1]*c[0]))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def orient(a, b, c, x):
    return det(difference(b, a), difference(c, a), difference(x, a))


def marks(faces):
    for o in range(10):
        neighbors = {face[(i+step) % len(face)] for face in faces for i, v in enumerate(face)
                     if v == o for step in (-1, 1)}
        if len(neighbors) != 3:
            continue
        for f, face in enumerate(faces):
            if o not in face and neighbors.isdisjoint(face):
                yield o, tuple(sorted(neighbors)), f


def face_slacks(points, face, o):
    a, b, c = (points[v] for v in face[:3])
    values = [orient(a, b, c, p) for p in points]
    slacks = [Q(v, values[o]) for v in values]
    assert all((s == 0 if i in face else s > 0) for i, s in enumerate(slacks))
    return slacks


def normalize(points, faces, mark):
    o, neighbors, f = mark
    a, b, c = (difference(points[i], points[o]) for i in neighbors)
    volume = det(a, b, c)
    slacks = face_slacks(points, faces[f], o)
    distances = tuple(slacks[i] for i in neighbors)
    affine, canonical = [], []
    for i, p in enumerate(points):
        v = difference(p, points[o])
        x = (Q(det(v, b, c), volume), Q(det(a, v, c), volume), Q(det(a, b, v), volume))
        assert min(x) >= 0
        weighted = tuple(r * xi for r, xi in zip(distances, x))
        scale = slacks[i] + sum(weighted)
        assert scale > 0
        y = tuple(2 * u / scale for u in weighted)
        assert min(y) >= 0 and sum(y) <= 2
        assert (sum(y) == 2) == (i in faces[f])
        if i != o and i not in neighbors:
            assert sum(y) > 1
        affine.append(x)
        canonical.append(y)
    for j, i in enumerate(neighbors):
        assert canonical[i] == tuple(int(k == j) for k in range(3))
    assert canonical[o] == (0, 0, 0)
    assert restore(canonical, [1/(2*r) for r in distances]) == affine
    return canonical


def restore(points, parameters):
    form = lambda y: 1 + sum((b-1)*yi for b, yi in zip(parameters, y))
    assert min(parameters) > 0 and all(form(y) > 0 for y in points)
    return [tuple(b*yi / form(y) for b, yi in zip(parameters, y)) for y in points]


def assembly(faces, mark):
    o, neighbors, anchored_face = mark
    def order(seen):
        if len(seen) == 10:
            return ()
        known = [h for h, f in enumerate(faces) if h == anchored_face or len(seen.intersection(f)) >= 3]
        options = [(tuple(h for h in known if v in faces[h]), v) for v in set(range(10))-seen]
        for walls, v in sorted(options, key=lambda x: (len(x[0]), x[1])):
            if len(walls) <= 3:
                rest = order(seen | {v})
                if rest is not None:
                    return ((v, walls),) + rest
        return None
    return order({o, *neighbors})


def eight_coordinates(faces, mark, order, *, given_points=None, given_values=None):
    """Encode or decode each new vertex in the intersection of its already known face planes."""
    assert (given_points is None) != (given_values is None)
    encode = given_points is not None
    o, neighbors, anchored_face = mark
    unit = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    points = {o: (0, 0, 0), **dict(zip(neighbors, unit))}
    values = []
    for v, walls in order:
        planes = []
        for h in walls:
            if h == anchored_face:
                a, b, c = [tuple(2*t for t in axis) for axis in unit]
            else:
                ids = sorted(set(faces[h]).intersection(points))[:3]
                a, b, c = (points[i] for i in ids)
            d, e = difference(b, a), difference(c, a)
            n = cross(d, e)
            planes.append((a, d, e, n, dot(n, a)))
        r = len(planes)
        if encode:
            x = given_points[v]
            if r == 0:
                new = list(x)
            elif r == 1:
                a, d, e, _, _ = planes[0]
                w = difference(x, a)
                dd, de, ee = dot(d, d), dot(d, e), dot(e, e)
                gram = dd*ee - de*de
                new = [Q(ee*dot(w, d)-de*dot(w, e), gram), Q(dd*dot(w, e)-de*dot(w, d), gram)]
            elif r == 2:
                new = [dot(x, cross(planes[0][3], planes[1][3]))]
            else:
                new = []
        else:
            new = given_values[len(values):len(values)+3-r]
        values.extend(new)
        if r == 0:
            result = tuple(new)
        elif r == 1:
            a, d, e, _, _ = planes[0]
            result = tuple(a[j]+new[0]*d[j]+new[1]*e[j] for j in range(3))
        else:
            normals = [row[3] for row in planes]
            rhs = [row[4] for row in planes]
            if r == 2:
                normals.append(cross(*normals))
                rhs.extend(new)
            determinant = det(*normals)
            inv = [cross(normals[(i+1)%3], normals[(i+2)%3]) for i in range(3)]
            result = tuple(Q(sum(rhs[i]*inv[i][j] for i in range(3)), determinant) for j in range(3))
        if encode:
            assert result == given_points[v]
        points[v] = result
    assert len(values) == 8 and len(points) == 10
    return values if encode else [points[i] for i in range(10)]


def correct_boundary(points, faces):
    for face in faces:
        a, b, c = (points[v] for v in face[:3])
        values = [orient(a, b, c, x) for x in points]
        residues = [v for i,v in enumerate(values) if i not in face]
        if any(values[i] for i in face) or not (min(residues) > 0 or max(residues) < 0):
            return False
        normal = cross(difference(b, a), difference(c, a))
        # Every directed polygon edge has every other corner of its face on the same interior side.
        for i, u in enumerate(face):
            w = face[(i+1) % len(face)]
            direction = difference(points[w], points[u])
            if any(dot(normal, cross(direction, difference(points[j], points[u]))) <= 0
                   for j in face if j not in (u, w)):
                return False
    return True


def six_volume(points, faces, o):
    return sum(abs(orient(points[o], points[face[0]], points[face[k]], points[face[k+1]]))
               for face in faces if o not in face for k in range(1, len(face)-1))


def verify_volume_polynomial(y, faces, mark):
    o, neighbors, _ = mark
    b = (Q(3, 4), Q(5, 4), Q(2))
    denominators = [1 + sum((t-1)*u for t, u in zip(b, v)) for v in y]
    all_indices = set(range(len(y)))
    moved = restore(y, b)

    def term(cell):
        return abs(orient(*(y[i] for i in cell))) * prod(denominators[i] for i in all_indices-set(cell))

    cells = [(o, face[0], face[k], face[k+1]) for face in faces if o not in face
             for k in range(1, len(face)-1)]
    volume_polynomial = sum(map(term, cells))
    assert six_volume(moved, faces, o) * prod(denominators) == prod(b) * volume_polynomial
    cap = (o, *neighbors)
    assert abs(orient(*(moved[i] for i in cap))) * volume_polynomial == six_volume(moved, faces, o)*term(cap)


def screened(points, faces, choices):
    hits = 0
    total_volume = six_volume(points, faces, 0)
    for o, neighbors, f in choices:
        slacks = face_slacks(points, faces[f], o)
        bound = prod(max(0, 1 - slacks[i]) for i in neighbors)
        cap = abs(orient(points[o], *(points[i] for i in neighbors)))
        assert bound * total_volume <= cap
        hits += 4*bound >= 3
    return hits


def main(archive):
    raw = archive.read_bytes()
    assert sha256(raw).hexdigest() == '14a4fc9451e4764d5b84d0ac2533d6638d69471d12e823201bbe68a939831486'
    with ZipFile(BytesIO(raw)) as z:
        specimens = json.loads(z.read('points.json'))
        with ZipFile(BytesIO(z.read('optimal-volume-templates.zip'))) as prior:
            maps = json.loads(prior.read('e17dual_setup.json'))['maps']
    sizes = Counter()
    ranks = Counter()
    total_marks = total_hits = layouts_hit = 0
    for key, points in specimens.items():
        faces = maps[int(key)]
        choices = list(marks(faces))
        total_marks += len(choices)
        for mark in sorted(choices, key=lambda m: -len(faces[m[2]])):
            order = assembly(faces, mark)
            if order is not None:
                break
        assert order is not None and sum(3-len(walls) for _, walls in order) == 8
        ranks.update(len(walls) for _, walls in order)
        sizes[len(faces[mark[2]])] += 1
        y = normalize(points, faces, mark)
        parameters = eight_coordinates(faces, mark, order, given_points=y)
        assert eight_coordinates(faces, mark, order, given_values=parameters) == y
        assert correct_boundary(y, faces)
        verify_volume_polynomial(y, faces, mark)
        if key in {'0', '57', '314'}:
            # Exercise all eight coordinates at once, at a genuinely different projective shape.
            for power in range(4, 90, 2):
                changed = [p+Q(i+1, 2**power) for i,p in enumerate(parameters)]
                deformed = eight_coordinates(faces, mark, order, given_values=changed)
                if correct_boundary(deformed, faces):
                    break
            assert correct_boundary(deformed, faces)
            assert eight_coordinates(faces, mark, order, given_points=deformed) == changed
            assert normalize(deformed, faces, mark) == deformed and deformed != y
        # Independently change all projective denominators in original physical coordinates.
        h = [p[0] + 2*p[1] - 3*p[2] for p in points]
        c = 1 + max(abs(s) for s in h)
        moved = [tuple(Q(a, c+s) for a in p) for p, s in zip(points, h)]
        assert normalize(moved, faces, mark) == y
        # In these canonical coordinates, every possible residual shape fails at this parameter.
        sample = restore(y, [Q(11, 2)] * 3)
        o, neighbors, f = mark
        observed = face_slacks(sample, faces[f], o)
        assert all(observed[i] == Q(1, 11) for i in neighbors)
        cap = abs(orient(sample[o], *(sample[i] for i in neighbors)))
        assert 4*cap >= 3*six_volume(sample, faces, o)
        hits = screened(points, faces, choices)
        total_hits += hits
        layouts_hit += hits > 0
    assert len(specimens) == 549 and total_marks == 7850
    assert sizes == {4: 288, 5: 242, 6: 19}
    assert ranks == {0: 302, 1: 1195, 2: 1096, 3: 701}
    print('PASS', len(specimens), 'projective round trips and moving-core volume checks.')
    print('PASS eight rational parameters on every layout. Known planes at each step:', dict(sorted(ranks.items())))
    print('PASS', total_marks, 'eligible corner/face marks. Largest opposite faces:', dict(sorted(sizes.items())))
    print('Reference coordinates detected:', layouts_hit, 'of 549 shapes,', total_hits, 'of 7850 marks.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions for the exact verification.')
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('gomboc-chain-chart-atlas.zip'))
