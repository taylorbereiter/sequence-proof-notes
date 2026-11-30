"""Certified enclosures for the center-dependent Fourier series, using integer intervals."""
from collections import defaultdict
from fractions import Fraction
from math import factorial, isqrt

UNIT = 1 << 55


def bounds(value):
    return value.numerator * UNIT // value.denominator, -(-value.numerator * UNIT // value.denominator)


def plus(a, b):
    return (a[0]+b[0], a[1]+b[1])


def negative(a):
    return (-a[1], -a[0])


def times(a, b):
    products = [x*y for x in a for y in b]
    return (min(products)//UNIT, -(-max(products)//UNIT))


def divide(a, k):
    assert k > 0
    return (a[0]//k, -(-a[1]//k))


def inv(a):
    assert a[0] > 0
    return (UNIT**2//a[1], -(-UNIT**2//a[0]))


def atan(x, count):
    total = Fraction()
    for j in range(count):
        total += (-1)**j*x**(2*j+1)/(2*j+1)
    next_total = total + (-1)**count*x**(2*count+1)/(2*count+1)
    return min(total,next_total), max(total,next_total)


def pi_bounds():
    a, b = atan(Fraction(1,5), 15), atan(Fraction(1,239), 5)
    return bounds(16*a[0]-4*b[1])[0], bounds(16*a[1]-4*b[0])[1]


PI = pi_bounds()
ONE = UNIT, UNIT


def cos_at_squared_length(j, radius):
    root = isqrt(j*UNIT**2)
    turns = plus(times(bounds(radius), (root, root+1)), bounds(Fraction(-5,8)))
    periods = (turns[0]+UNIT//2)//UNIT
    turns = turns[0]-periods*UNIT, turns[1]-periods*UNIT
    x = times(turns, (2*PI[0],2*PI[1]))
    assert max(map(abs,x)) <= Fraction(63,20)*UNIT
    x2 = times(x, x)
    val = ONE
    for k in reversed(range(1,13)):
        val = plus(ONE, negative(divide(times(x2,val), (2*k)*(2*k-1))))
    remainder = bounds(Fraction(63,20)**26 / factorial(26))[1]
    return val[0]-remainder, val[1]+remainder


def class_coefficients(K):
    # Group via the eight signed permutations, avoiding transcendental center characters.
    sums = defaultdict(lambda: [0,0,0,0])
    for a in range(K+1):
        for b in range(a+1):
            j = a*a + b*b
            if not 0 < j <= K*K:
                continue
            orbit = {(x*sa,y*sb) for x,y in [(a,b),(b,a)] for sa in [-1,1] for sb in [-1,1]}
            for x,y in orbit:
                sums[j][0] += 1
                sums[j][1] += (1,-1)[(x+y)%2]
                sums[j][2] += (1,-1)[x%2]
                sums[j][3] += (1,0,-1,0)[x%4]
    return sums


def oscillations(radius, K):
    sums = [(0,0)]*4
    for j, coeffs in class_coefficients(K).items():
        fourth = isqrt(isqrt(j*UNIT**4))
        weight = inv(times(times(PI,PI), (j*fourth,j*(fourth+1))))
        term = times(cos_at_squared_length(j,radius), weight)
        for i,c in enumerate(coeffs):
            signed = (c*term[0], c*term[1])
            sums[i] = plus(sums[i], (min(signed),max(signed)))
    # Outside the cutoff, compare each vector with area on its unit tile.
    # The tile displacement is < 1, and pi > 3, giving this upper bound.
    root = isqrt((K-1)*UNIT**2)
    tail = times(bounds(Fraction(4,3)*(1+Fraction(1,K))**3), inv((root,root+1)))[1]
    return sums, tail


def main():
    K = 196
    old, tail = oscillations(Fraction(57,5),K)
    for i in range(2):
        assert old[i][1]+tail < -UNIT//25
        print("First radius, center", i, "upper bound", (old[i][1]+tail)/UNIT)
    new, tail = oscillations(Fraction(638,25),K)
    for i in range(3):
        gap = new[3][0]-new[i][1]-2*tail
        assert gap > UNIT//24 + 1
        print("Quarter-axis center versus half-period class",i,"lower gap",gap/UNIT)


if __name__ == "__main__":
    main()
