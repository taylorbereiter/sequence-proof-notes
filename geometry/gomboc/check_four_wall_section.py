"""Verify two rational sections forcing distinct strict local maxima of distance."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import json
import sys


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def determinant(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
           -a[1]*(b[0]*c[2]-b[2]*c[0])
           +a[2]*(b[0]*c[1]-b[1]*c[0]))


def intersection(rows):
    columns = list(zip(*rows))
    divisor = determinant(*columns[:3])
    return tuple(Fraction(determinant(*(columns[3] if j == i else columns[j]
                 for j in range(3))), divisor) for i in range(3))


def det2(a, b):
    return a[0]*b[1]-a[1]*b[0]


def section(rows, indices, plane):
    a, b, c, h = plane
    assert c > 0
    lines = {}
    for i in indices:
        x, y, z, k = rows[i]
        lines[i] = (c*x-z*a, c*y-z*b, c*k-z*h)
    # Some three outward projected normals positively span R^2.
    def bounded(i, j, k):
        turns = [det2(lines[u],lines[v]) for u,v in ((i,j),(j,k),(k,i))]
        return min(turns) > 0 or max(turns) < 0
    assert any(bounded(*triple) for triple in combinations(indices, 3))
    vertices = {}
    for i,j in combinations(indices, 2):
        u,v,k = lines[i]
        w,z,l = lines[j]
        div = u*z-v*w
        if div == 0:
            continue
        x,y = Fraction(k*z-v*l,div), Fraction(u*l-k*w,div)
        if all(p*x+q*y <= r for p,q,r in lines.values()):
            vertices[i,j] = (x,y,(h-a*x-b*y)/c)
    assert len(vertices) == len(indices)
    assert len(set(vertices.values())) == len(vertices)
    return vertices


def check(solid_path, centroid_report):
    rows = json.loads(Path(solid_path).read_bytes())['planes']
    canonical = ''.join(' '.join(map(str,row))+'\n' for row in rows).encode('ascii')
    digest = sha256(canonical).hexdigest()
    assert digest == '1189a7e782ca94b2ebebd1a9078d55bb4446caddd01882d68d0b1de52f5de02d'
    assert digest == centroid_report['input_sha256']
    if 'centroid_floor_times_2_to_160' in centroid_report:
        lo = centroid_report['centroid_floor_times_2_to_160']
        hi = [a+1 for a in lo]
        bits = 160
    else:
        lo,hi,bits = (centroid_report[k] for k in ('centroid_low','centroid_high','bits'))
    scale = 1 << bits
    poles = list(product(*[(Fraction(a,scale),Fraction(b,scale)) for a,b in zip(lo,hi)]))
    marks = []
    for labels,incidences in [((54,70,76),(54,70,76,95)),
                              ((0,21,66),(0,21,66,71,90,91))]:
        point = intersection([rows[i] for i in labels])
        slacks = [r[-1]-dot(r[:3],point) for r in rows]
        assert min(slacks) == 0
        assert tuple(i for i,s in enumerate(slacks) if s==0) == incidences
        marks.append(point)
    results = []
    for walls,plane,claimed in [
        ((12,46,70,122),(93712,98826,5028,100000),3284126),
        ((12,39,46,70,122),(290694,89051,47002,100000),3782519)
    ]:
        sides = [dot(plane[:3],p)-plane[3] for p in marks]
        assert sides[0]*sides[1] < 0
        polygon = section(rows,walls,plane)
        bounds = []
        for p,z in product(marks,polygon.values()):
            diff = [x-y for x,y in zip(p,z)]
            lower = min(dot(p,p)-dot(z,z)-2*dot(c,diff) for c in poles)
            assert lower > 0
            bounds.append(lower**2/(4*dot(diff,diff)))
        guard2 = min(bounds)
        guard = isqrt(guard2.numerator*10**16//guard2.denominator)
        assert guard >= claimed and guard2 > Fraction(claimed,10**8)**2
        results.append((len(walls),sorted(polygon),guard))
    return results


if __name__ == '__main__':
    folder = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    for size,edges,guard in check(folder/'endpoint.json',json.loads((folder/'general.json').read_bytes())):
        print(size,'walls, corner pairs',edges,'pole clearance >=',guard,'/ 100000000')
