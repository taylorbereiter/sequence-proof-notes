"""Exact endpoint volume bounds for the remaining layout-0 sector."""

from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json
import sys

from chain19_coordinates import CELLS, det
from chain19_fiber import build


def check(archive):
    with ZipFile(archive) as z:
        row = json.loads(z.read('witnesses.json'))[0]
    assert row['layout'] == 0
    faces, source, displacement, _ = build(row)
    a = (Q(-118650,54407), Q(-7467254,2230687), Q(-82899,54407))
    b, c, d = (0,0,1), (0,1,0), (1,0,0)
    sector = [c] + [tuple(Q(x+y,2) for x,y in zip(c,v)) for v in (a,b,d)]
    caps = set()
    for i in range(10):
        neighbors = {f[(k+step)%len(f)] for f in faces for k,v in enumerate(f) if i == v
                     for step in (-1,1)}
        if len(neighbors) == 3:
            caps.add(tuple(sorted((i,*neighbors))))
    max_tetra = max_cap = Q(0)
    for weights in sector:
        for t in (Q(0), Q(1,3)):
            points = source[:]
            points[0] = tuple(x+t*u for x,u in zip(source[0],displacement))
            points[1] = tuple(x+sum(w*(source[v][k]-x) for w,v in zip(weights,(3,5,9)))
                              for k,x in enumerate(source[1]))

            def volume(cell):
                return abs(det(*(points[i] for i in cell)))

            total = sum(map(volume,CELLS))
            # Independently integrate a boundary fan from a different corner.
            by_boundary = sum(volume((3,f[0],f[k],f[k+1])) for f in faces if 3 not in f
                              for k in range(1,len(f)-1))
            assert total == by_boundary and total > 0
            max_tetra = max(max_tetra, max(Q(volume(s),total) for s in combinations(range(10),4)))
            max_cap = max(max_cap, max(Q(volume(s),total) for s in caps))
    assert max_tetra == Q(24932535369525,35554289979337) < Q(71,100)
    assert max_cap == Q(15977967767325,35554289979337) < Q(45,100)
    print('PASS all 210 quadruples at each of eight parameter endpoints.')
    print('Whole-sector upper bounds: tetrahedra', max_tetra, 'and simple corner caps', max_cap)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions for the exact verification.')
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('gomboc-chain19-geometry.zip'))
