"""Check the four separating planes with only rational arithmetic."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


VERTICES = ((1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1))
GAP = Fraction(9,100)


def form(x):
    a,b,c = x
    return (a*a,b*b,c*c,2*a*b,2*a*c,2*b*c)


def primitive(row):
    denominator = lcm(*(Fraction(v).denominator for v in row))
    integers = [int(v*denominator) for v in row]
    divisor = gcd(*integers)
    assert divisor > 0
    return tuple(v//divisor for v in integers)


def cut_options(group, t):
    other = [i for i in range(4) if i not in group]
    witness = max(min(group),min(other))
    root, smaller = form(VERTICES[0]), form(VERTICES[witness])
    rows = set()
    for i,j in product(group,other):
        z = [t*a+(1-t)*b for a,b in zip(VERTICES[i],VERTICES[j])]
        rows.add(primitive([a+GAP*b-c for a,b,c in zip(form(z),root,smaller)]))
    return sorted(rows)


def base_rows():
    rs = [form(v) for v in VERTICES]
    rows = [primitive([x-y for x,y in zip(a,b)]) for a,b in zip(rs,rs[1:])]
    for v in product(range(-2,3), repeat=3):
        if any(v) and gcd(*v) == 1 and next(x for x in v if x) > 0:
            rows.append(primitive(form(v)))
    return rows


# A leaf lists (row index, numerator, denominator) of its positive combination.
# Each internal node selects a cut and includes every possible failing corner.
A = ((1,400,1),(2,4400,21),(18,1700,21),(40,100,21),(52,1,7),(53,4,3))
B = ((1,400,1),(2,4000,21),(22,1700,21),(43,100,21),(53,4,3),(54,1,7))
C = ((1,400,1),(2,4000,21),(21,100,21),(22,1700,21),(53,4,3),(54,1,7))
D = ((1,8000,21),(2,4000,21),(4,100,21),(5,1700,21),(52,1,7),(53,4,3))
E = ((1,400,1),(2,4400,21),(13,100,21),(18,1700,21),(52,1,7),(53,4,3))
F = ((1,400,1),(2,4000,21),(21,100,21),(22,1700,21),(52,1,7),(53,4,3))
G = ((1,6800,21),(2,4000,21),(5,1700,21),(9,100,21),(53,4,3),(54,1,7))
H = ((1,6800,21),(2,4000,21),(4,100,21),(5,1700,21),(53,4,3),(54,1,7))
CUTS = [cut_options((0,),Fraction(1,4))]
CUTS += [cut_options((0,j),Fraction(1,2)) for j in (1,2,3)]
PROOF = [3, [0, A, [2, B, C], D], [0, E, F, [1, G, H]]]


def check(node, rows):
    if isinstance(node, tuple):
        total = [0]*6
        for j,n,d in node:
            assert 0 <= j < len(rows) and n > 0 and d > 0
            total = [a+Fraction(n,d)*b for a,b in zip(total,rows[j])]
        assert total == [-v for v in form(VERTICES[0])]
        return (0,1)
    cut, *children = node
    options = CUTS[cut]
    assert len(options) == len(children)
    counts = [check(child,rows+[row]) for child,row in zip(children,options)]
    return (1+sum(a for a,_ in counts), sum(b for _,b in counts))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled.')
    assert check(PROOF,base_rows()) == (5,8)
    e = Fraction(1,90)
    assert 8*e+8*e**2 == Fraction(182,2025) < GAP
    assert 1/(1+e) == Fraction(90,91)
    print('PASS four tetrahedral cuts, five branching nodes and eight exact contradictions.')
    print('PASS any inscribed tetrahedron in a mono-unstable solid occupies less than 90/91.')
