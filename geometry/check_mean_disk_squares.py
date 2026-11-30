"""Exact torus-cell bounds at small radii and numerical checks of the perimeter term."""

from fractions import Fraction as F
from math import asin, fsum, isqrt, pi, sqrt


def square_count(points):
    count = 0
    for x, y in points:
        for u, v in points:
            dx, dy = u-x, v-y
            if (x-dy, y+dx) in points and (u-dy, v+dx) in points:
                count += 1
    return count  # The zero-length side is intentional.


def grid_enclosure(radius, mesh):
    """For each cell enclose every translated disk by integer distance tests."""
    sites = [(x,y) for x in range(-radius, radius+2)
             for y in range(-radius, radius+2)]
    lower = upper = 0
    boundary = (mesh*radius)**2
    for a in range(mesh):
        for b in range(mesh):
            inner, outer = set(), set()
            for x,y in sites:
                dx0, dx1 = mesh*x-a-1, mesh*x-a
                dy0, dy1 = mesh*y-b-1, mesh*y-b
                nearest = max(0,dx0,-dx1)**2 + max(0,dy0,-dy1)**2
                farthest = max(dx0**2,dx1**2) + max(dy0**2,dy1**2)
                if nearest <= boundary:
                    outer.add((x,y))
                if farthest <= boundary:
                    inner.add((x,y))
            lower += square_count(inner)
            upper += square_count(outer)
    return F(lower,mesh**2), F(upper,mesh**2)


def sqrt_interval(x, scale=10**18):
    lo = isqrt(x.numerator * scale**2 // x.denominator)
    return F(lo,scale), F(lo+1,scale)


def atan_interval(q):
    x = F(1,q)
    partial = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(32))
    return partial, partial + x**65/65


def pi_interval():
    alo, ahi = atan_interval(5)
    blo, bhi = atan_interval(239)
    return 16*alo-4*bhi, 16*ahi-4*blo


def asin_root_interval(x):
    """Power series for asin(sqrt(x)); each omitted coefficient is at most one."""
    if x == 0:
        return F(0), F(0)
    assert 0 < x <= F(1,2)
    coeff = F(1)
    power = F(1)
    partial = F(0)
    for k in range(60):
        partial += coeff * power
        coeff *= F((2*k+1)**2, (2*k+2)*(2*k+3))
        power *= x
    rlo, rhi = sqrt_interval(x)
    return rlo*partial, rhi*(partial+power/(1-x))


def exact_mean_bounds(radius):
    """Enclose sum_s [πR²−sqrt(j(4R²−j))−4R² asin(sqrt(j)/(2R))+j]."""
    r2 = radius**2
    m = isqrt(2*r2)
    mult = {}
    for x in range(-m,m+1):
        for y in range(-m,m+1):
            j = x*x+y*y
            if j < 2*r2:
                mult[j] = mult.get(j,0)+1
    pl, ph = pi_interval()
    low = high = F(0)
    for j, times in mult.items():
        sl, sh = sqrt_interval(F(j*(4*r2-j)))
        al, ah = asin_root_interval(F(j,4*r2))
        low += times*(pl*r2-sh-4*r2*ah+j)
        high += times*(ph*r2-sl-4*r2*al+j)
    return low, high


def normalized_correction(radius):
    """Floating point diagnostics only."""
    r2 = radius**2
    m = isqrt(2*r2)
    vals = []
    for x in range(-m,m+1):
        for y in range(-m,m+1):
            j = x*x+y*y
            if j < 2*r2:
                vals.append(pi*r2-sqrt(j*(4*r2-j))-4*r2*asin(sqrt(j)/(2*radius))+j)
    return (fsum(vals)-(pi-2)*pi*r2**2)/radius


if __name__ == "__main__":
    for radius in (1,2,3):
        lower, upper = grid_enclosure(radius,24)
        analytic_lo, analytic_hi = exact_mean_bounds(radius)
        assert lower < analytic_lo <= analytic_hi < upper
        assert analytic_hi-analytic_lo < F(1,10**12)
        print(f"R={radius}: exact grid brackets the formula in ({float(lower):.6f}, "
              f"{float(upper):.6f}); analytic mean {float(analytic_lo):.10f}.")
    for radius in (8,16,32,64,128):
        print(f"R={radius:3}: normalized perimeter correction {normalized_correction(radius):.6f}")
