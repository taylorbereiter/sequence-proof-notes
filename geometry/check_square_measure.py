"""Independent checks for the square integral. Python standard library only."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import asin, cos, pi, sin, sqrt


def disk_quadrature(n):
    """Integrate the condition that all four actual vertices are in the disk."""
    assert n % 2 == 0
    radius = 1 / sqrt(pi)
    # A rigid rotation places the center at (rho,0). A W direction modulo pi/2
    # can be reflected into [0,pi/4], where its largest axial projection is cos.
    def weights(k):
        return 1 if k in (0, n) else 4 if k % 2 else 2

    literal_sum = area_sum = 0.0
    for j in range(n + 1):
        angle = (pi/4)*j/n
        projection = cos(angle)
        for k in range(n + 1):
            rho = radius*k/n
            slack = radius*radius-rho*rho
            # Solve rho^2 + r^2 + 2*rho*r*projection <= radius^2.
            upper = slack/(sqrt(slack + (rho*projection)**2) + rho*projection)
            weight = weights(j)*weights(k)*rho
            literal_sum += weight*upper                 # integrate dr
            area_sum += weight*upper**2                  # integrate 2*r dr
    # Composite Simpson in rho and angle, integrating the center angle and
    # reflecting the remaining pi/4 sector to the full quarter-turn.
    jacobian = (radius/n/3)*(pi/(4*n)/3)*(2*pi)*2
    return jacobian*literal_sum, jacobian*area_sum


def check_disk():
    literal = 4*(sqrt(2)-1)/(3*sqrt(pi))
    area = (pi-2)/(4*pi)
    # Independently integrate in Cartesian coordinates. Fix the direction of w
    # (a factor pi/2); in any of 8 congruent sectors take 0 <= y <= x.
    # Then r <= sqrt(R^2-y^2)-x. Integrating x first leaves powers two
    # (literal measure) and three (corrected measure), each at 0 <= y/R <= 1/sqrt(2).
    a = 1/sqrt(2)
    theta = asin(a)
    radius = 1/sqrt(pi)
    quadratic = a + (2/3)*((1-a*a)**1.5-1)
    cubic = 3*theta/4 + sin(2*theta)/4 - sin(4*theta)/16 - 3*a*a/2 + a**4/2
    assert abs(2*pi*radius**3*quadratic-literal) < 1e-14
    assert abs((4*pi/3)*radius**4*cubic-area) < 1e-14
    results = [disk_quadrature(n) for n in (32, 64, 128, 256)]
    for value, target in zip(results[-1], (literal, area)):
        assert abs(value-target) < 1e-10
    print("Disk of area 1; composite Simpson integration from the vertex test")
    for n, (literal_n, area_n) in zip((32, 64, 128, 256), results):
        print(f"  n={n:3}: literal dr={literal_n:.12f}  corrected 2r dr={area_n:.12f}")
    print(f"  formulas:         {literal:.12f}                  {area:.12f}")
    print(f"  full four-dimensional integral I = {2*area:.12f}")


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def scale(t, a):
    return t*a[0], t*a[1]


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def quarter(a):
    return -a[1], a[0]


def squares_by_side(points):
    """Choose one CCW oriented side, then reconstruct the other two vertices."""
    seen = set()
    oriented = 0
    for a, b in product(points, repeat=2):
        if a == b:
            continue
        rotated = quarter(sub(b, a))
        c, d = add(b, rotated), add(a, rotated)
        if c in points and d in points:
            oriented += 1
            seen.add(tuple(sorted((a, b, c, d))))
    assert oriented == 4*len(seen)
    return seen


def squares_by_metric(points):
    """An unordered quadruple is a square iff its six squared distances fit."""
    seen = set()
    for four in combinations(sorted(points), 4):
        distances = sorted((a[0]-b[0])**2 + (a[1]-b[1])**2
                           for a, b in combinations(four, 2))
        s = distances[0]
        if distances == [s]*4+[2*s]*2:
            seen.add(four)
    return seen


def squares_by_center(points):
    """Choose an ordered opposite pair; reconstruct vertices from doubled z,w."""
    seen = set()
    orientations = 0
    for a, c in product(points, repeat=2):
        if a == c:
            continue
        center, vector = add(a, c), sub(a, c)
        twice_b = add(center, quarter(vector))
        twice_d = sub(center, quarter(vector))
        integral = all(x % 2 == 0 for x in (*twice_b, *twice_d))
        assert integral == (len({n % 2 for n in (*center, *vector)}) == 1)
        if integral:
            b = (twice_b[0]//2, twice_b[1]//2)
            d = (twice_d[0]//2, twice_d[1]//2)
            if b in points and d in points:
                orientations += 1
                seen.add(tuple(sorted((a, b, c, d))))
    assert orientations == 4*len(seen)
    return seen


def check_grids():
    # Doubled (Re z, Im z, Re w, Im w) have 2 allowed parity classes out of 16.
    # Each class in the original, undoubled coordinates has covolume one.
    residue_cases = list(product(range(2), repeat=4))
    valid = []
    for a, b, c, d in residue_cases:
        z, w = (a, b), (c, d)
        # Both coordinates of each doubled vertex must be even.
        if all(x % 2 == 0 for v in (w, quarter(w), scale(-1, w), scale(-1, quarter(w)))
               for x in add(z, v)):
            valid.append((a, b, c, d))
    assert valid == [(0,0,0,0), (1,1,1,1)]
    assert Q(len(valid), 4) == Q(1,2)  # lattice density / orientations

    for n in range(1, 11):
        points = set(product(range(n), repeat=2))
        actual = squares_by_side(points)
        assert squares_by_center(points) == actual
        if n <= 5:
            assert squares_by_metric(points) == actual
        # Bounding-box side t permits t edge slopes; (n-t)^2 placements.
        assert len(actual) == sum(t*(n-t)**2 for t in range(1, n))
        assert 12*len(actual) == n*n*(n*n-1)
    disk = {(x,y) for x,y in product(range(-3,4), repeat=2) if x*x+y*y <= 9}
    punctured = {(x,y) for x,y in product(range(5), repeat=2) if (x+2*y) % 5}
    for shape in (disk, punctured):
        assert squares_by_side(shape) == squares_by_center(shape) == squares_by_metric(shape)
    print("Square grids n=1..10 give n^2(n^2-1)/12; square-grid coefficient = 1/12.")
    print("Side and center enumerate the same squares; four-point metric test agrees")
    print("on grids n<=5, a lattice disk, and a punctured grid. Center factor = 2/4.")


def check_cyclic_form():
    # q=e^{i theta/2} with rational cosine and sine, constructed on the unit circle.
    q_values = {(Q(1),Q(0)), (Q(-1),Q(0)), (Q(0),Q(1)), (Q(0),Q(-1))}
    for j in range(-4, 5):
        t = Q(j,3)
        q_values.add(((1-t*t)/(1+t*t), 2*t/(1+t*t)))
    points = list(product(range(-2,3), repeat=2))
    count = 0
    for z, w in product(points, repeat=2):
        u, v = add(z, w), quarter(sub(z, w))
        for q in q_values:
            alpha, beta = q
            assert alpha*alpha+beta*beta == 1
            left = add(z, mul(mul(q,q), w))
            right = mul(q, sub(scale(alpha,u), scale(beta,v)))
            assert left == right
            count += 1
    # Complex determinant of (z,w) -> (z+w,i(z-w)) is -2i.
    determinant = sub(mul((1,0),(0,-1)), mul((1,0),(0,1)))
    assert sum(v*v for v in determinant) == 4
    print(f"Cyclic identity passed {count} exact rational cases; real Jacobian = 4.")


if __name__ == "__main__":
    check_disk()
    check_grids()
    check_cyclic_form()
