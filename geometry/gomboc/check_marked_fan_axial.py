"""Exact examples for the marked boundary tetrahedron's axial moment bound."""
from fractions import Fraction as F
from itertools import combinations, product


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b))


def det(a, b, c):
    return sum(a[i] * (b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))


def cell_volume(apex, triangle):
    return abs(det(*(diff(p, apex) for p in triangle))) / 6


def triangulate(f, alternate=False):
    f = tuple(f)
    if alternate:
        f = f[1:]+f[:1]
    return [(f[0],f[i],f[i+1]) for i in range(1,len(f)-1)]


def conditional(cells, a, b, known):
    d = p0 = q0 = F(0)
    pieces = []
    for w, tri in cells:
        fixed = [v[2] for v in tri if v in known]
        p, q = sum(fixed), sum(h*h for h in fixed)
        k = 3-len(fixed)
        dj = F(k,k+1)
        d += w*dj
        p0 += w*p/(k+1)
        q0 += w*(q+F(p*p,k+1))
        pieces.append((w,p,q,dj))
    assert (b-p0)**2 <= d*(a-q0)
    if not d:
        assert b == p0 and a == q0
    probes = [F(j,8) for j in range(-8,25)]
    if d:
        probes.append((b-p0)/d)
    for t in probes:
        right = 2*t*b + sum(w*(q+p*p-2*t*p-dj*max(0,t-p)**2)
                            for w,p,q,dj in pieces)
        assert a >= right


def audit(label, points, faces, apex_index, expected, apex_fans, equality=False):
    points = [tuple(map(F,p)) for p in points]
    apex = points[apex_index]
    # Reconstruct every maximal coplanar support set directly from triples.
    supports = set()
    for i,j,k in combinations(range(len(points)),3):
        u,v = diff(points[j],points[i]),diff(points[k],points[i])
        heights = [det(u,v,diff(p,points[i])) for p in points]
        if (max(heights)>0 and min(heights)==0) or (min(heights)<0 and max(heights)==0):
            supports.add(frozenset(q for q,t in enumerate(heights) if not t))
    assert supports == set(map(frozenset,faces))

    # Independent integration from the arithmetic mean of all true vertices.
    center = tuple(sum(p[i] for p in points)/len(points) for i in range(3))
    total = first = second = F(0)
    for face in faces:
        for ids in triangulate(face,alternate=True):
            tri = [points[i] for i in ids]
            vol = cell_volume(center,tri)
            hs = [center[2]]+[p[2] for p in tri]
            avg = sum(hs)/4
            total += vol
            first += vol*avg
            second += vol*(F(4,5)*avg**2+sum(h*h for h in hs)/20)
    mu, nu = first/total, second/total
    assert (total,mu,nu)==expected
    a,b = 20*nu-8*mu,4*mu-1
    count = 0
    for triangles in apex_fans:
        cells = []
        for tri in triangles:
            vs = tuple(points[i] for i in tri)
            volume = cell_volume(apex,vs)
            assert volume > 0
            cells.append((volume/total,vs))
        assert sum(w for w,tri in cells)==1
        levels = [(w,[v[2] for v in tri]) for w,tri in cells]
        assert a==sum(w*(sum(h)**2+sum(v*v for v in h)) for w,h in levels)
        assert b==sum(w*sum(h) for w,h in levels)
        d = sum(w*F(k,k+1) for w,h in levels for k in [sum(v>0 for v in h)])
        marked_mass = sum(w for w,h in levels if not any(h))
        assert b*b <= d*a <= F(3,4)*(1-marked_mass)*a
        if label=="two-cell equality":
            assert marked_mass==F(4,5) and d==F(1,10) and d*a==F(1,400)
        assert (d*a==b*b)==equality
        if a:
            assert marked_mass<=1-4*b*b/(3*a)
        zeros = {p for p in points if not p[2]}
        conditional(cells,a,b,set())
        conditional(cells,a,b,zeros)
        for p in points:
            conditional(cells,a,b,zeros|{p})
        conditional(cells,a,b,set(points))
        count+=1
    print(f"{label}: volume={total}, mean={mu}, second moment={nu}, {count} fans")


if __name__=="__main__":
    assert __debug__
    simplex = [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
    faces = list(combinations(range(4),3))
    audit("tetrahedron",simplex,faces,3,(F(1,6),F(1,4),F(1,10)),
          [[(0,1,2)]],True)
    extra = (F(1,4),F(-1,4),F(1,4))
    faces = [(0,1,2),(0,2,3),(1,2,3),(0,1,4),(0,3,4),(1,3,4)]
    audit("two-cell equality",simplex+[extra],faces,3,(F(5,24),F(21,80),F(17,160)),
          [[(0,1,2),(0,1,4)]],True)
    cube = [(0,0,0),(1,0,0),(1,1,0),(0,1,0),
            (0,0,1),(1,0,1),(1,1,1),(0,1,1)]
    faces = [(0,1,2,3),(1,2,6,5),(2,3,7,6),(0,1,5,4),(0,3,7,4),(4,5,6,7)]
    fans = [[t for face,alternate in zip(faces[:3],choices) for t in triangulate(face,alternate)]
            for choices in product((False,True),repeat=3)]
    audit("cube",cube,faces,4,(F(1),F(1,2),F(1,3)),fans)
    print("PASS: all moment bounds, conditional cuts, and equality examples")
