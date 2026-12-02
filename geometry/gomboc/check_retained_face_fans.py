"""Check volume formulas for the seven corners retained by the quarter-volume test."""

import gzip
import json
import runpy
import sys
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def archive(directory, name, digest):
    raw = (directory / name).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return ZipFile(BytesIO(raw))


def edges(face):
    return [tuple(sorted((a, b))) for a, b in zip(face, face[1:] + face[:1])]


def simple_cuts(faces, retained):
    """Each returned face list is valid in every realization of the original layout."""
    yield faces
    edge_set = set(edge for face in faces for edge in edges(face))
    vertices = set(x for edge in edge_set for x in edge)
    for vertex in sorted(vertices - retained):
        link = sorted(b if a == vertex else a for a, b in edge_set if vertex in (a, b))
        if len(link) != 3 or len(vertices) <= 4:
            continue
        shortened = [tuple(x for x in face if x != vertex) for face in faces]
        boundary = [face for face in shortened if len(face) >= 3] + [tuple(link)]
        yield from simple_cuts(boundary, retained)


def polygon_families(faces, keep):
    families = set()
    for intermediate in simple_cuts(faces, set(keep)):
        polygons = [tuple(x for x in face if x in keep) for face in intermediate]
        # Canonicalization keeps cyclic order, up to reversal.
        normalized = []
        for polygon in polygons:
            if len(polygon) < 3:
                continue
            words = [p[i:] + p[:i] for p in (polygon, polygon[::-1]) for i in range(len(p))]
            normalized.append(min(words))
        families.add(tuple(sorted(normalized)))
    return families


def exact_for_every_realization(polygons, keep):
    """Closed surface, or a single boundary cycle of at most five corners."""
    if len(polygons) < 2 or {i for face in polygons for i in face} != set(keep):
        return False
    sides = Counter(e for face in polygons for e in edges(face))
    assert max(sides.values()) <= 2
    rim = [e for e, n in sides.items() if n == 1]
    if not rim:
        return True
    if len(rim) > 5:
        return False
    incidence = Counter(i for e in rim for i in e)
    # A finite simple 2-regular graph with at most five edges is a single cycle.
    return all(n == 2 for n in incidence.values())


def fan_volume(polygons, keep, tetra):
    return max(sum(tetra[tuple(sorted((apex, face[0], b, c)))]
                   for face in polygons if apex not in face
                   for b, c in zip(face[1:], face[2:])) for apex in keep)


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def chord_function(points):
    vectors = {e: minus(points[e[1]], points[e[0]]) for e in combinations(range(10), 2)}

    @cache
    def normal(e, f):
        return cross(vectors[e], vectors[f])

    @cache
    def magnitude(e, f, g):
        a, b, c = normal(e, f)
        x, y, z = vectors[g]
        return abs(a*x + b*y + c*z)

    return lambda keep: max(magnitude(e, f, g) for e, f, g in combinations(combinations(keep, 2), 3))


def main(directory):
    assert __debug__
    with archive(directory, 'gomboc-quarter-volume-benchmarks.zip',
                 '21617c39434f109415631b707fb3d9175783941fe4b120cd455fe91a0f71f431') as source, TemporaryDirectory() as temp:
        ratios = json.loads(gzip.decompress(source.read('ratios.json.gz')))
        source.extract('replay.py', temp)
        retained = runpy.run_path(str(Path(temp) / 'replay.py'))['retained']
    with archive(directory, 'gomboc-three-mass-tests-all-layouts.zip',
                 'f392a767f2562ab1d7f9ff11727f85405e4ae2b8de548bca5929257719333beb') as source:
        rows = json.loads(source.read('three-mass-tests-half.json'))
        atlas = source.read('gomboc-chain-chart-atlas.zip')
        with TemporaryDirectory() as temp:
            code = Path(temp) / 'volume.py'
            code.write_bytes(source.read('three-mass-tests-direct.py'))
            api = runpy.run_path(str(code))
    assert sha256(atlas).hexdigest() == api['ATLAS_HASH']
    with ZipFile(BytesIO(atlas)) as source:
        points = json.loads(source.read('points.json'))
        with ZipFile(BytesIO(source.read('optimal-volume-templates.zip'))) as nested:
            atlas_faces = json.loads(nested.read('e17dual_setup.json'))['maps']

    with archive(directory, 'gomboc-peak-path-joint-census.zip',
                 '38b395e1e8ce4debdb980631169dc1de5beca8ea58cf8ce399330bca1041d108') as source:
        assert atlas_faces == json.loads(source.read('atlas.json'))
        census = json.loads(gzip.decompress(source.read('remaining.json.gz')))

    counts = Counter()
    for layout, face, power, *_ in rows:
        cases = ratios.get(str(layout), {})
        if not cases:
            continue
        faces = [tuple(f) for f in atlas_faces[layout]]
        original_edges = list(dict.fromkeys(e for f in faces for e in edges(f)))
        points_here = api['image'](points[str(layout)], None if face is None else list(faces[face]), power)
        absolute, signs = api['signs'](points_here)
        tetra = dict(zip(api['FOUR'], absolute))
        total = api['hull_volume'](tuple(range(10)), 1023, signs, absolute)
        chords = chord_function(points_here)
        universal = set()
        for key, ratio in cases.items():
            keep = tuple(map(int, key.split(',')))
            hull = Fraction(ratio) * total
            assert hull.denominator == 1
            hull = int(hull)
            families = polygon_families(faces, keep)
            best = max(fan_volume(family, keep, tetra) for family in families)
            exact = any(exact_for_every_realization(family, keep) for family in families)
            if exact:
                assert best == hull
                universal.add(keep)
            assert best <= hull
            counts['hulls'] += 1
            counts['universal exact hulls'] += exact
            counts['benchmark exact hulls'] += best == hull
            if 4 * hull >= 3 * total:
                chord = chords(keep)
                assert chord <= hull
                counts['benchmark failing hulls'] += 1
                counts['benchmark fan detects'] += 4 * best >= 3 * total
                counts['benchmark chord detects'] += 4 * chord >= 3 * total
                counts['benchmark either detects'] += 4 * max(best, chord) >= 3 * total
        for tree, root, mask in census[str(layout)]:
            keep = retained(tree, root, original_edges)
            if keep is not None:
                counts['applicable marks'] += mask.bit_count()
                counts['universal exact marks'] += (keep in universal) * mask.bit_count()
    assert counts == {'hulls':6906, 'universal exact hulls':5620, 'benchmark exact hulls':6354,
                      'benchmark failing hulls':1264, 'benchmark fan detects':1253,
                      'benchmark chord detects':846, 'benchmark either detects':1253,
                      'applicable marks':20171, 'universal exact marks':17598}
    print(json.dumps(counts, indent=2))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
