"""Verify the quarter-volume theorem using integer interval arithmetic."""

from fractions import Fraction as Q
from functools import lru_cache
from math import factorial


# One turn angle of pi is N angular units. Projected lengths are bounded
# outwards in units of 1/S. B is the largest tilt, in angular units.
N, S = 32768, 10**6
B = 15 * N // 128


def ceil_div(a, b):
    return -(-a // b)


def arctan_bounds(inverse):
    terms = [Q((-1)**j, (2*j + 1) * inverse**(2*j + 1)) for j in range(12)]
    return sum(terms), sum(terms[:-1])


a, b = arctan_bounds(5)
c, d = arctan_bounds(239)
# Machin's identity follows by the tangent addition formula.
pi_low, pi_high = 16*a - 4*d, 16*b - 4*c
assert Q(31415926, 10**7) < pi_low < pi_high < Q(31415927, 10**7)
PI_LOW, PI_HIGH = Q(31415926, 10**7), Q(31415927, 10**7)


@lru_cache(None)
def positive_cosine(units, divisor=1, upper=True):
    """Outward integer bound for max(0,cos(pi*units/(N*divisor)))."""
    if units <= 0:
        return S
    if 2 * units >= N * divisor:
        return 0
    x = (PI_LOW if upper else PI_HIGH) * units / (N * divisor)
    # The alternating Taylor series with last degree 12 bounds from above;
    # degree 14 bounds from below.
    last = 6 if upper else 7
    y = S * sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(last + 1))
    return ceil_div(y.numerator, y.denominator) if upper else y.numerator // y.denominator


def cap_product(a, b):
    return ceil_div(a * b, S)


def cap_power(a, n):
    return ceil_div(a**n, S**(n-1))


COS_B_LO = positive_cosine(B, 1, False)
assert 2*COS_B_LO > S


def divide_by_cos_b(value):
    return ceil_div(S * value, COS_B_LO)


SHORT = tuple(divide_by_cos_b(cap_power(positive_cosine(N-B, j+1), j+1))
              for j in (1, 2))


def bounds(box, tilted):
    (left, right), *turns = box
    if tilted:
        amplitude = divide_by_cos_b(cap_power(positive_cosine(left, 2), 2))
        gap = N - right + B
    else:
        amplitude = positive_cosine(left)
        gap = N - right
    # Every corner has norm at most 1, so sec(B) < 2 is a valid initial cap.
    long = [0, 0] + [2*S] * 6
    for depth in (2, 3, 4):
        for j in range(depth, 8):
            factors = j - depth + 1
            terminal = cap_power(positive_cosine(gap, factors), factors)
            long[j] = min(long[j], cap_product(amplitude, terminal))
        if depth < 4:
            lo, hi = turns[depth - 2]
            amplitude = cap_product(amplitude, positive_cosine(lo))
            gap -= hi
    retained_caps = sorted(long[1:5] + list(SHORT), reverse=True)
    full_caps = sorted(retained_caps + long[5:8], reverse=True)
    return sum(retained_caps[:3]), full_caps[:3]


def clears(box, tilted):
    retained_sum, caps = bounds(box, tilted)
    if sum(caps) < S:
        # A full root-fan tetrahedron always contains three distinct nonroots.
        return True
    if retained_sum >= S:
        return False
    for H in (22*S//100, 20*S//100, 24*S//100, 26*S//100):
        # Every synthetic tetrahedron has levels 1,-a,-b,-c, with each of
        # a,b,c at least H. The part above -H is a single tetrahedron.
        a, b, c = (max(cap, H) for cap in caps)
        lhs = 3*(S - retained_sum + 4*H) + 4*(S-a-b-c)
        if lhs * (S+a) * (S+b) * (S+c) > 4*(S+H)**4:
            return True
    return False


def cover(tilted):
    start = (B, N) if tilted else (0, N//2)
    todo = [(start, (0, N//2), (0, N//2))]
    leaves = 0
    while todo:
        box = todo.pop()
        if clears(box, tilted):
            leaves += 1
            continue
        axis = max(range(3), key=lambda i: box[i][1]-box[i][0])
        lo, hi = box[axis]
        assert hi-lo > 1, (tilted, box, bounds(box, tilted))
        mid = (lo+hi)//2
        for segment in ((lo, mid), (mid, hi)):
            todo.append(box[:axis] + (segment,) + box[axis+1:])
    return leaves


if __name__ == "__main__":
    for branch in (False, True):
        print("PASS", "saturated tilt" if branch else "aligned tilt",
              cover(branch), "interval boxes", flush=True)
    print("PASS: more than one quarter of the volume is omitted.")
