"""Exact finite checks of the virtual-score and boundary-interaction formulas."""
from fractions import Fraction
from itertools import combinations, product
from random import Random


def turn(z):
    return -z[1], z[0]


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def sub(z, w):
    return z[0]-w[0], z[1]-w[1]


def norm_square(z):
    return z[0]*z[0]+z[1]*z[1]


def virtual_score(points, p):
    """A square at p has one starting counterclockwise side there."""
    count = 0
    for a in points:
        if a == p:
            continue
        b = turn(sub(a, p))
        if add(p, b) in points and add(a, b) in points:
            count += 1
    return count


def lens_score(center, denominator, radius2, p, sites):
    """Count the opposite corner q using the parity and three disk tests."""
    def centered(z):
        return sub((denominator*z[0], denominator*z[1]), center)

    x = centered(p)
    nx = norm_square(x)
    total = 0
    for q in sites:
        if q == p or (p[0]+p[1]-q[0]-q[1]) % 2:
            continue
        y = centered(q)
        ny = norm_square(y)
        cross = x[0]*y[1]-x[1]*y[0]
        total += ny <= radius2 and nx+ny+2*abs(cross) <= 2*radius2
    return total


def disk_scores():
    sites = list(product(range(-15, 16), repeat=2))
    points = {z for z in sites
              if (16*z[0]-5)**2+(16*z[1]-6)**2 <= 36637}
    for p in sites:
        assert lens_score((5,6),16,36637,p,sites) == virtual_score(points,p)
    removed, added = (-5,11), (12,3)
    assert virtual_score(points, removed) == 83
    assert virtual_score(points-{removed}, added) == 84
    print(f"Exact parity-lens scores for {len(sites)} occupied and unoccupied sites agree with side counts.")


def two_point_kernel():
    # Use exact rational points on the unit circle in every quadrant.
    p = (1,0)
    checked = set()
    for a,b in product(range(1,23), range(-22,23)):
        t = (Fraction(a*a-b*b, a*a+b*b), Fraction(2*a*b, a*a+b*b))
        if 0 in t or t in checked:
            continue
        checked.add(t)
        assert norm_square(t) == 1
        j = turn(sub(t,p))
        adjacent = 0
        for e in (j,(-j[0],-j[1])):
            s = (add(p,e),add(t,e))
            adjacent += all(norm_square(x) <= 1 for x in s)
        assert adjacent == (t[0] > 0)
        mid = tuple(Fraction(x+y,2) for x,y in zip(p,t))
        c = tuple(z+v/2 for z,v in zip(mid,j))
        d = tuple(z-v/2 for z,v in zip(mid,j))
        assert max(norm_square(c), norm_square(d)) > 1
    print(f"Angular codegree checked at {len(checked)} exact rational directions off the four transition angles.")


def incident_squares(p, others):
    squares = set()
    for t in others - {p}:
        j = turn(sub(t, p))
        for w in (j, (-j[0],-j[1])):
            squares.add(frozenset([t,add(p,w),add(t,w)]))
        sum_pt = add(p,t)
        numer = add(sum_pt,j)
        if not any(v % 2 for v in numer):
            c=tuple(v//2 for v in numer)
            d=tuple(v//2 for v in sub(sum_pt,j))
            squares.add(frozenset([t,c,d]))
    return squares


def variations():
    rng = Random(458)
    base = {(x,y) for x,y in product(range(-5,6),repeat=2) if x*x+y*y <= 17}
    ring = sorted(p for p in product(range(-6,7),repeat=2) if p not in base)
    for _ in range(40):
        k = rng.randrange(1, 12)
        removed = set(rng.sample(sorted(base),k))
        added = set(rng.sample(ring,k))
        changed = removed|added
        new = (base-removed)|added
        support = base|new
        squares = {frozenset({p}|corners) for p in support
                   for corners in incident_squares(p,support) if corners<=support}
        first = sum(virtual_score(base,t) for t in added)-sum(virtual_score(base,t) for t in removed)
        second = 0
        at_least_three = 0
        for square in squares:
            changes = square & changed
            at_least_three += len(changes) >= 3
            for p,t in combinations(changes,2):
                if square-{p,t} <= base:
                    second += 1 if (p in added)==(t in added) else -1
        delta = (sum(virtual_score(new,p) for p in new)-
                 sum(virtual_score(base,p) for p in base))//4
        assert abs(delta-first-second) <= 5*at_least_three
        assert delta <= first+3*k*(k-1)
        for p in rng.sample(sorted(base|new),8):
            squares = incident_squares(p,base|new)
            linear = 0
            multi = 0
            for corners in squares:
                edits = corners & changed
                multi += len(edits) >= 2
                linear += sum((1 if t in added else -1) for t in edits if corners-{t} <= base)
            actual = virtual_score(new,p)-virtual_score(base,p)
            assert abs(actual) <= 3*k
            assert abs(actual-linear) <= 4*multi
    print("All 40 total-count and 320 virtual-score perturbations passed the multilinear error bounds.")


def radial_cost():
    # Unit-mass radial boxes have exact first moment z+1/2 for z=0,1,...
    for positive,negative in product(range(64),repeat=2):
        p=positive.bit_count()
        n=negative.bit_count()
        twice_cost=sum((2*z+1)*(((positive>>z)&1)+((negative>>z)&1)) for z in range(6))
        assert twice_cost>=p*p+n*n>=(p-n)**2
        exact = (positive==(1<<p)-1 and negative==(1<<n)-1 and min(p,n)==0)
        assert (twice_cost==(p-n)**2)==exact
    print("All 4,096 two-sided radial profiles passed the first-moment and equality tests.")


if __name__ == "__main__":
    disk_scores()
    two_point_kernel()
    variations()
    radial_cost()
