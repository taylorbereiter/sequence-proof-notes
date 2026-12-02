"""Verify the smallest subsets explaining the failed quarter-volume benchmark tests."""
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


def source(directory, name, digest):
    payload = (directory / name).read_bytes()
    assert sha256(payload).hexdigest() == digest
    return ZipFile(BytesIO(payload))


def main(directory):
    assert __debug__
    with source(directory, 'gomboc-quarter-volume-benchmarks.zip',
                '21617c39434f109415631b707fb3d9175783941fe4b120cd455fe91a0f71f431') as archive:
        ratios = json.loads(gzip.decompress(archive.read('ratios.json.gz')))
        decisive_rows = json.loads(archive.read('last-affine-assignments.json'))

    with source(directory, 'gomboc-three-mass-tests-all-layouts.zip',
                'f392a767f2562ab1d7f9ff11727f85405e4ae2b8de548bca5929257719333beb') as archive:
        rows = json.loads(archive.read('three-mass-tests-half.json'))
        atlas = archive.read('gomboc-chain-chart-atlas.zip')
        with TemporaryDirectory() as temp:
            implementation = Path(temp) / 'volume.py'
            implementation.write_bytes(archive.read('three-mass-tests-direct.py'))
            api = runpy.run_path(str(implementation))
    assert sha256(atlas).hexdigest() == api['ATLAS_HASH']
    with ZipFile(BytesIO(atlas)) as archive:
        points = json.loads(archive.read('points.json'))
        with ZipFile(BytesIO(archive.read('optimal-volume-templates.zip'))) as template:
            faces = json.loads(template.read('e17dual_setup.json'))['maps']

    counts = Counter()
    decisive = {}
    for layout, face, power, *_ in rows:
        cases = [tuple(map(int, key.split(',')))
                 for key, value in ratios.get(str(layout), {}).items()
                 if Fraction(value) >= Fraction(3, 4)]
        if not cases:
            continue
        chart = None if face is None else faces[layout][face]
        vertices = api['image'](points[str(layout)], chart, power)
        tetrahedra, signs = api['signs'](vertices)

        @cache
        def volume(labels):
            mask = sum(1 << i for i in labels)
            return api['hull_volume'](labels, mask, signs, tetrahedra)

        total = volume(tuple(range(10)))
        assert 4 * max(tetrahedra) < 3 * total
        for retained in cases:
            size = next(k for k in (5, 6, 7)
                        if any(4 * volume(subset) >= 3 * total
                               for subset in combinations(retained, k)))
            counts[size] += 1
            for tree, root, rest, coordinates, _ in decisive_rows.get(str(layout), []):
                if tuple(coordinates) == retained:
                    decisive[layout, tree, root, rest] = size
    assert counts == {5: 134, 6: 828, 7: 302}
    assert len(decisive) == 5
    assert all(size == (5 if layout == 76 else 6)
               for (layout, tree, root, rest), size in decisive.items())
    print('Smallest sufficient subset size and number of retained hulls:', dict(sorted(counts.items())))
    print('Sizes for the five final labeled assignments:', sorted(decisive.items()))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
