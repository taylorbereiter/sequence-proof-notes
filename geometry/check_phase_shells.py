"""Check the shell identities and finite directed comparisons in the proofs."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def is_prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def shell(n):
    sites = set()
    for x in range(-isqrt(n), isqrt(n) + 1):
        y = isqrt(n - x*x)
        if x*x + y*y == n:
            sites.add((x, y))
            sites.add((x, -y))
    return sites


def check_phase_shells():
    tests = 0
    for p in range(5, 1200, 4):
        if not is_prime(p):
            continue
        sites = shell(p)
        assert len(sites) == 8
        for a in (1, 2, 3, 4, 8):
            assert shell(p*a*a) == {(a*x, a*y) for x, y in sites}
            tests += 1
    # In the general Newton bound the first four small power sums imply
    # small elementary coefficients. Check a rational numerical margin.
    eps = F(1, 8)
    for j in range(1, 5):
        assert eps * (1 + (j-1)*eps) / j <= eps
    assert 8 - 7 * eps * 8 >= 1
    print(tests, "prime-shell equalities and the rational power-sum margin passed")


def sq_distance(point, center):
    return (point[0]-center[0])**2 + (point[1]-center[1])**2


def circle_center(a, b, c):
    vx, vy = b[0]-a[0], b[1]-a[1]
    wx, wy = c[0]-a[0], c[1]-a[1]
    det = vx*wy-vy*wx
    if det == 0:
        return None
    h = b[0]*b[0]+b[1]*b[1]-a[0]*a[0]-a[1]*a[1]
    k = c[0]*c[0]+c[1]*c[1]-a[0]*a[0]-a[1]*a[1]
    return F(h*wy-k*vy, 2*det), F(vx*k-wx*h, 2*det)


def check_circular_selections():
    points = list(product(range(-6, 7), repeat=2))
    tests = 0
    for center in [(F(3, 29), F(7, 31)), (F(13, 31), F(7, 19))]:
        ordered = sorted(points, key=lambda p: sq_distance(p, center))
        for n in (1, 2, 3, 4, 5, 7, 9, 12, 17, 22, 30):
            A = set(ordered[:n])
            # Try triples among the closest inside/outside comparisons.
            candidates = ordered[max(n-10, 0):n+12]
            found = False
            for a, b, c in combinations(candidates, 3):
                v = circle_center(a, b, c)
                if v is None or max(abs(t) for t in v) > 1:
                    continue
                q = sq_distance(a, v)
                if q > 16:  # All sites at this radius belong to the test box.
                    continue
                if any(sq_distance(p, v) > q for p in A):
                    continue
                if any(sq_distance(p, v) < q for p in points if p not in A):
                    continue
                tied = {p for p in points if sq_distance(p, v) == q}
                held, omitted = tied & A, tied - A
                if not held or not omitted:
                    continue
                direction = center[0]-v[0], center[1]-v[1]
                def projection(p):
                    return p[0]*direction[0]+p[1]*direction[1]
                assert min(map(projection, held)) > max(map(projection, omitted))
                found = True
                break
            assert found, (n, center)
            tests += 1
    print(tests, "strict disks recovered by a linear threshold on a tied circle")


if __name__ == "__main__":
    check_phase_shells()
    check_circular_selections()
