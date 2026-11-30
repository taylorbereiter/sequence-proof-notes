"""Exact radial-moment comparison over all lattice-reflection center classes."""
from fractions import Fraction
from math import isqrt


def weight_sum(radius_num, denominator, ux, uy):
    """Return denominator² times sum of the parabolic radial weight."""
    total = 0
    for px in range(-((radius_num-ux)//denominator), (radius_num+ux)//denominator+1):
        available = radius_num**2-(denominator*px-ux)**2
        max_ordinate = isqrt(available)
        lo = -((max_ordinate-uy)//denominator)
        hi = (max_ordinate+uy)//denominator
        if lo > hi:
            continue
        length = hi-lo+1
        sum_y = (hi+lo)*length//2
        sum_y2 = (hi*(hi+1)*(2*hi+1) - (lo-1)*lo*(2*lo-1))//6
        total += length*(available-uy**2) + 2*uy*denominator*sum_y - denominator**2*sum_y2
    return total


def main():
    # This common denominator represents s=1444.62, (7,3)/32, and a 1/200 grid.
    q = 800
    r = 72231*(q//50)
    R = Fraction(r,q)
    for a,b in [(0,0),(3,1),(5,5)]:
        check = weight_sum(47,8,a,b)
        literal = sum(max(0,47**2-(8*x-a)**2-(8*y-b)**2)
                      for x in range(-7,8) for y in range(-7,8))
        assert check == literal
    winner = weight_sum(r, q, 7*q//32, 3*q//32)
    half = q//2
    grid = [tuple((a,0) for a in range(0,half+1,q//200)),
            tuple((half,b) for b in range(0,half+1,q//200)),
            tuple((a,a) for a in range(0,half+1,q//200))]
    cell_square = Fraction(2,200**2)
    # All three segments fit inside the unit box. A larger integer square covers
    # every lattice site with an active radial term anywhere on any segment.
    site_count_bound = (2*(int(R)+3)+1)**2
    semiconvexity_cost = site_count_bound*cell_square/4
    # sqrt(R)<39; use this in the denominator to obtain rigorous lower bounds.
    assert R < 39**2
    # The Volterra estimate in the note bounds |W-P| by 4/(2 pi^3 R)
    # times sum |v|^(-7/2) <= 8*zeta(5/2) <= 40/3 by grouping max-norm shells.
    bessel_cost = 4*Fraction(40,3)/(2*27*R)
    for i,segment in enumerate(grid):
        maximum = max(weight_sum(r,q,a,b) for a,b in segment)
        margin = (Fraction(winner-maximum,q*q)-semiconvexity_cost)/(39*R)-2*bessel_cost
        assert margin > Fraction(1,50)
        print("Mirror class",i,"lower bound",float(margin))

if __name__ == "__main__":
    main()
