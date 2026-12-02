"""Check a determinant on an exact line of projective charts for the layout-0 solid."""

import json
import sys
from hashlib import sha256
from io import BytesIO
from math import factorial, prod
from pathlib import Path
from zipfile import ZipFile

from check_projective_corner_frame import orient


P = 1000003
PATH = (0, 7, 1, 3, 2, 6, 4, 5, 9, 8)
EDGES = tuple((PATH[i], PATH[i+1]) for i in (0, 1, 2, 4, 6, 8))


def determinant(rows):
    a = [[v % P for v in row] for row in rows]
    value = 1
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            value = -value
        value = value * a[j][j] % P
        inv = pow(a[j][j], -1, P)
        for i in range(j+1, len(a)):
            multiplier = a[i][j] * inv
            a[i] = [(x-multiplier*y) % P for x,y in zip(a[i],a[j])]
    return value % P


def symmetric_row(x, y):
    return [x[0]*y[0], x[1]*y[1], x[2]*y[2], x[0]*y[1]+x[1]*y[0],
            x[1]*y[2]+x[2]*y[1], x[0]*y[2]+x[2]*y[0]]


def event(t, points, cells, drop=0):
    # Homogeneous line A(t)=(1,t,2t,3t).
    A = (1, t, 2*t, 3*t)
    z = [(1,*p) for p in points]
    den = [sum(x*y for x,y in zip(v,A)) % P for v in z]
    if 0 in den:
        return None
    inv = [pow(d,-1,P) for d in den]
    D = prod(den) % P
    mass = [volume * prod(inv[i] for i in cell) % P for cell,volume in cells]
    N = D * sum(mass) % P
    if not N:
        return None
    grad_D = [D * sum(v[j]*a for v,a in zip(z,inv)) % P for j in range(4)]
    grad_N = [sum(w * D * sum(z[i][j]*inv[i] for i in range(10) if i not in cell)
                  for w,(cell,_) in zip(mass,cells)) % P for j in range(4)]
    center_term = [(N*u - D*v) % P for u,v in zip(grad_D,grad_N)]
    # Independent direct centroid from the positive tetrahedral fan, as a rational identity mod P.
    center = [sum(w*sum(z[i][j]*inv[i] for i in cell) for w,(cell,_) in zip(mass,cells))
              * pow(4*sum(mass),-1,P) % P for j in range(4)]
    assert [(4*N*D*k) % P for k in center] == center_term
    rows = []
    for i,j in EDGES:
        c = [(4*N*D*inv[i]*u-v) % P for u,v in zip(z[i],center_term)]
        e = [(den[i]*v-den[j]*u) % P for u,v in zip(z[i],z[j])]
        assert sum(x*y for x,y in zip(c,A)) % P == sum(x*y for x,y in zip(e,A)) % P == 0
        rows.append(symmetric_row(c[:drop]+c[drop+1:], e[:drop]+e[drop+1:]))
    value = determinant(rows)
    incident_divisor = prod(d**max(0, sum(i in e for e in EDGES)-1) for i,d in enumerate(den))
    return value * pow((N*D)**3 * A[drop]**4 * incident_divisor, -1, P) % P


def main(archive):
    raw = archive.read_bytes()
    assert sha256(raw).hexdigest() == '14a4fc9451e4764d5b84d0ac2533d6638d69471d12e823201bbe68a939831486'
    with ZipFile(BytesIO(raw)) as z:
        points = [tuple(a+b for a,b in zip(v,(1,2,4))) for v in json.loads(z.read('points.json'))['0']]
        with ZipFile(BytesIO(z.read('optimal-volume-templates.zip'))) as earlier:
            faces = json.loads(earlier.read('e17dual_setup.json'))['maps'][0]
    adjacency = {frozenset((v,face[(i+1)%len(face)])) for face in faces for i,v in enumerate(face)}
    assert set(PATH) == set(range(10)) and all(frozenset(e) in adjacency for e in zip(PATH,PATH[1:]))
    assert set(i for e in EDGES for i in e) == set(PATH)
    cells = [(0,f[0],f[i],f[i+1]) for f in faces if 0 not in f for i in range(1,len(f)-1)]
    cells = [(c,abs(orient(*(points[i] for i in c)))) for c in cells]
    # P is prime. Consecutive samples allow finite-difference interpolation and extra checks.
    assert all(P % d for d in range(2,1001))
    values = [event(t,points,cells) for t in range(1,103)]
    assert all(n is not None for n in values)
    for t in (1, 2, 3, 73):
        assert len({event(t,points,cells,j) for j in range(4)}) == 1
    differences = values[:]
    coeffs = []
    while differences:
        coeffs.append(differences[0])
        differences = [(y-x) % P for x,y in zip(differences,differences[1:])]
    degree = max(i for i,a in enumerate(coeffs) if a)
    leading = coeffs[degree]*pow(factorial(degree),-1,P) % P
    assert (degree, leading) == (42, 672401)
    print('PASS direct physical centroid and gradient agree on', len(values), 'projective charts.')
    print('PASS all four coordinate deletions agree. Finite-field degree:', degree,
          'leading coefficient:', leading)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions for the exact verification.')
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('gomboc-chain-chart-atlas.zip'))
