"""Exact fixtures and algebra for a pair of forced polar opposition coefficients."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial


def solve(matrix, values):
    rows = [[F(x) for x in row] + [F(y)] for row, y in zip(matrix, values, strict=True)]
    n = len(rows)
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        denom = rows[i][i]
        rows[i] = [x / denom for x in rows[i]]
        for j in range(n):
            if j != i:
                factor = rows[j][i]
                rows[j] = [x - factor * y for x, y in zip(rows[j], rows[i])]
    return [r[-1] for r in rows]


def opposition(source, other):
    # The three vector equations and the prescribed sum of 3.
    matrix = [list(c) for c in zip(*other)]
    return solve(matrix + [[1] * 4], [-x for x in source] + [3])


def integral(i, j):
    return F(factorial(i) * factorial(j), factorial(i + j + 2))


def roofed(c):
    # Integrate 1, y, z and t over 0 <= t <= ell(y,z) on the unit triangle.
    terms = [(0, 0, c), (1, 0, 1-c), (0, 1, 1-c)]
    volume = sum(v * integral(i, j) for i, j, v in terms)
    y = sum(v * integral(i + 1, j) for i, j, v in terms) / volume
    z = sum(v * integral(i, j + 1) for i, j, v in terms) / volume
    q = sum(v * w * integral(i + k, j + m)
            for i, j, v in terms for k, m, w in terms) / (2 * volume)
    assert y == z == (c + 3) / (4 * (c + 2))
    assert q == (c*c + 2*c + 3) / (4 * (c + 2))
    assert c - (c-1)*(y+z) - q == q
    source = (1/(1-y-z), 1/(1-y-z), 0)
    others = [(-1/y, 0, 0), (0, -1/z, 0), (0, 0, -1/q),
              ((c-1)/q, (c-1)/q, 1/q)]
    weights = opposition(source, others)
    assert min(weights) > 0 and weights[0] == weights[1] and weights[2] == weights[3]
    pair = weights[0] + weights[1]
    assert pair == (c+3)*(2*c+1)/((c+1)*(c+2))
    if c >= 1:
        direction = (1, 1, 1-c)
        projections = [abs(sum(x*y for x, y in zip(r, direction))) for r in [source, *others]]
        assert projections[0] == 4*(c+2)/(c+1) and projections[0] > max(projections[1:])
    return pair


def truncated(a, b):
    k = a*b*b
    x = (1-k*a)/(4*(1-k))
    y = (1-k*b)/(4*(1-k))
    s = x + 2*y
    t = x/a + 2*y/b
    source = (-1/x, 0, 0)
    others = [(0, -1/y, 0), (0, 0, -1/y), (1/(1-s),)*3,
              (-1/(a*(t-1)), -1/(b*(t-1)), -1/(b*(t-1)))]
    weights = opposition(source, others)
    pair = weights[0] + weights[1]
    assert min(weights) > 0 and weights[0] == weights[1]
    assert pair == 2*(1-a*b**3)*(1-a**2*b)/((1-a*b)*(1+a*b)*(1-a*b**2))
    return pair


def multiply(p, q):
    # Integer coefficient pairs represent p[0] + p[1] sqrt(6).
    return p[0]*q[0] + 6*p[1]*q[1], p[0]*q[1] + p[1]*q[0]


def maximize():
    # The numerator of [7-2 sqrt(6)]-R(c) is
    # (5-2 sqrt(6)) (c-1-sqrt(6))^2; compare the three coefficients.
    k = (5, -2)
    b = (1, 1)
    assert multiply(k, (-2, -2)) == (14, -6)
    assert multiply(k, multiply(b, b)) == (11, -4)
    assert 25 > 4*6


def int_affine_product(a, b):
    """Integral of affine functions multiplied on one of five base triangles of area 1/10."""
    return (sum(a)*sum(b) + sum(x*y for x,y in zip(a,b))) / 120


def fan(c, eps):
    points = [(F(j,5), 1-F(j,5)) for j in range(6)]
    volume = my = mz = mt = F(0)
    planes = []
    boundary = set()
    for j in range(5):
        s = F(j*(j+1),10)
        alpha, beta = eps*(j-s), -eps*s
        planes.append((alpha,beta))
        xy = [(0,0),points[j],points[j+1]]
        y, z = zip(*xy)
        low = [alpha*a+beta*b for a,b in xy]
        high = [c+(1-c)*(a+b) for a,b in xy]
        heights = [q-p for p,q in zip(low,high)]
        assert min(heights)>0
        for (a,b),h in zip(xy,low):
            assert h == eps*sum(max(0,a-F(i,5)*(a+b)) for i in range(1,5))
            boundary.add((a,b,h))
        volume += sum(heights)/30
        my += int_affine_product(y,heights)
        mz += int_affine_product(z,heights)
        mt += (int_affine_product(high,high)-int_affine_product(low,low))/2
    assert len(boundary)==7 and len(set(planes))==5
    y,z,t = my/volume,mz/volume,mt/volume
    source=(1/(1-y-z),1/(1-y-z),0)
    d=c-(c-1)*(y+z)-t
    others=[(-1/y,0,0),(0,-1/z,0),((c-1)/d,(c-1)/d,1/d)]
    for a,b in planes:
        d=t-a*y-b*z
        others.append((a/d,b/d,-1/d))
    direction=(1,1,1-c)
    projs=[abs(sum(x*j for x,j in zip(r,direction))) for r in [source,*others]]
    assert projs[0]>max(projs[1:])
    extremes=[]
    for ids in combinations(range(8),4):
        try:
            w=opposition(source,[others[i] for i in ids])
        except StopIteration:
            continue  # The coefficient columns are linearly dependent.
        if min(w)>=0:
            extremes.append(sum(q for i,q in zip(ids,w) if i in (0,1)))
    assert extremes
    return min(extremes),max(extremes)


def check_map186():
    # Index roof vertices over (0,0),(1,0),(0,1) by 0..2, the floor apex
    # by 3, and the six floor vertices on y+z=1, in increasing y, by 4..9.
    facets=[(0,1,2),(0,2,4,3),(0,3,9,1),(1,2,4,5,6,7,8,9)]
    facets.extend((3,j,j+1) for j in range(4,9))
    labels=(8,6,7,9,2,1,0,3,4,5)
    stored=[(0,9,1),(1,9,2),(0,3,9),(0,1,2,7,6,5,4,3),(2,9,8,7),
            (3,4,9),(4,5,9),(5,6,8,9),(6,7,8)]
    def cycle(f):
        return min(seq[i:]+seq[:i] for seq in (f,f[::-1]) for i in range(len(seq)))
    named=[cycle(tuple(labels[v] for v in f)) for f in facets]
    atlas=[cycle(f) for f in stored]
    assert sorted(named)==sorted(atlas)
    assert (atlas.index(named[3]),atlas.index(named[1]),atlas.index(named[2]))==(3,4,7)
    edges={tuple(sorted((u,v)))for f in facets for u,v in zip(f,f[1:]+f[:1])}
    assert len(facets)==9 and len(edges)==17 and len({v for e in edges for v in e})==10


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    for n in range(1, 21):
        for d in range(1, 9):
            roofed(F(n, d))
    for a in (F(1,4), F(1,2), F(7,8), F(9,10)):
        for b in (F(1,5), F(1,2), F(23,24)):
            truncated(a, b)
    assert roofed(F(3)) == F(21, 10)
    assert truncated(F(7,8), F(23,24)) == F(20796014, 9903415)
    maximize()
    check_map186()
    lo,hi=fan(F(7,2),F(1,10000))
    assert lo>F(21,10)
    print('Roof heights (3,1,1): forced pair = 21/10.')
    print('Oblique simplex truncation: forced pair = 20796014/9903415.')
    print('Maximum in the roofed family = 7-2 sqrt(6), attained at c=1+sqrt(6).')
    print('17-edge fan with c=7/2, epsilon=1/10000: exact feasible pair interval',lo,hi)
