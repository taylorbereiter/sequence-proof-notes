"""Integer upper bounds on how much sky a shadow child can add to its parent."""
from fractions import Fraction
from math import isqrt


SCALE = 10**8


def ceil_div(a, b):
    return -(-a // b)


def ceil_sqrt(a):
    root = isqrt(a)
    return root + (root * root < a)


def cosine_upper(count):
    """Outward-rounded cosine at the left end of each azimuth interval."""
    out = []
    for j in range(count):
        t = Fraction(333 * j, 106 * 2 * count)  # 333/106 < pi
        term = value = Fraction(1)
        for index in range(1, 7):
            term *= -t*t / ((2*index-1)*(2*index))
            value += term
        out.append(ceil_div(SCALE*value.numerator, value.denominator))
    return out


def increment(lower, upper, parent, cosines):
    """Return an upper area in units of 2*pi/(2*len(cosines)*SCALE)."""
    if not SCALE <= lower <= upper or not lower <= parent:
        raise ValueError("Invalid radial bounds")
    bottom = SCALE*SCALE // upper
    transverse_sq = parent*parent - lower*lower
    total = 0
    for cosine in cosines:
        b_sq = ceil_div(transverse_sq * cosine*cosine, SCALE*SCALE)
        denom = lower*lower + b_sq
        radical = ceil_sqrt(b_sq * (denom - SCALE*SCALE))
        top = ceil_div(SCALE*(lower*SCALE + radical), denom)
        total += min(SCALE, top) - bottom
    return total


def certify(kappa, bins, angles):
    cap = Fraction(kappa)*SCALE
    assert cap.denominator == 1
    cap = int(cap)
    grid = [SCALE + (cap-SCALE)*i//bins for i in range(bins+1)]
    cosines = cosine_upper(angles)
    greatest = max(increment(lo, hi, cap, cosines) for lo,hi in zip(grid,grid[1:]))
    normalized = Fraction(greatest, 2*angles*SCALE)
    # The sphere has normalized area two and the root covers at most 1-1/kappa.
    count = (1 + 1/Fraction(kappa)) / normalized
    vertices = 1 + ceil_div(count.numerator, count.denominator)
    print(f"kappa <= {kappa}, maximum added area / (2*pi) <= {normalized}, "
          f"at least {vertices} vertices")
    return vertices, normalized


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert certify("3", 1024, 128)[0] >= 10
    assert certify("1.0446", 1024, 128)[0] >= 250
