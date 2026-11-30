"""Check the needle polynomial and the forced pair of weights with exact fractions."""
from fractions import Fraction as F


def check_needles():
    # Homogeneous of degree two in (L,M), degree two in r: a 3x3 grid
    # at L=1 proves the polynomial identity, including its leading terms.
    for m in range(3):
        area = 1 + F(m, 2)
        first_moment = F(1, 2) + F(m, 3)
        for r in [F(0), F(1, 2), F(1)]:
            average = 1 - r / 2 + m * (r / 2 - r**2 / 3)
            diff = area * (area - first_moment) - first_moment * average
            expected = (r / 4 + m * (1 - r + 2*r**2) / 12
                        + m**2 * (3*(1-r)**2 + r**2) / 36)
            assert diff == expected >= 0


def check_trapezoids():
    for j in range(1, 20):
        a = F(j, 20)
        m = 2*(1-a**3)/(3*(1-a**2))
        opposite = 2*(2*a+1)/((1+a)*(2+a))
        other = (2-opposite)/2
        # Original centroid is (m/2,m/2). In the pyramid the base's
        # z-component is -1 and each side normal's z-component is 1/3.
        assert 2/(m-a) == 2*opposite/(1-m)-4*other/m
        assert F(1,3)*(1+opposite+2*other)-1 == 0
        assert (1-m)*(2+m/(m-a)) == opposite
        den = (1+a)*(2+a)
        assert 4*den-2*(2*a+1)*(3+2*a) == 2*(1-2*a-2*a*a)
    a = F(1, 3)
    assert 1 + 2*(2*a+1)/((1+a)*(2+a)) == F(29, 14)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_needles()
    check_trapezoids()
    print("PASS. Planar needle identities and forced pyramid pair, including 29/14.")
