"""Independent small exact checks of the strict full-disk comparator."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd

from strict_disks import enum


def diagonal_score(sites):
    pairs = 0
    for (x, y), (a, b) in combinations(sites, 2):
        z = (x+a+y-b, y+b+a-x)
        w = (x+a-y+b, y+b-a+x)
        if z[0] % 2 == 0 and z[1] % 2 == 0:
            if (z[0]//2, z[1]//2) in sites and (w[0]//2, w[1]//2) in sites:
                pairs += 1
    assert pairs % 2 == 0
    return pairs//2


def transverse_cells():
    """Visit all open cells of the bisector arrangement in a square chamber.

    Throughout [0,1/2]^2 the nine sites in [-1,1]^2 are within sqrt(9/2),
    while all sites outside [-2,2]^2 have distance at least 5/2. Thus this
    independent comparison covers every strict disk of sizes 1 through 9.
    """
    sites = [(x, y) for x in range(-2, 3) for y in range(-2, 3)]
    lines = set()
    half = F(1, 2)
    for (x, y), (u, v) in combinations(sites, 2):
        a, b = 2*(u-x), 2*(v-y)
        c = u*u+v*v-x*x-y*y
        extrema = [0, a*half, b*half, (a+b)*half]
        if c < min(extrema) or c > max(extrema):
            continue
        common = gcd(gcd(a, b), c)
        if a < 0 or (a == 0 and b < 0):
            common = -common
        lines.add((a//common, b//common, c//common))
    cuts = {F(0), half}
    for a, b, c in lines:
        if a:
            cuts.update([F(c, a), (c-b*half)/a])
    for (a, b, c), (d, e, f) in combinations(lines, 2):
        det = a*e-b*d
        if det:
            cuts.add(F(c*e-b*f, det))
    xs = sorted(x for x in cuts if 0 <= x <= half)
    observed = set()
    for x0, x1 in zip(xs, xs[1:]):
        x = (x0+x1)/2
        cuts_y = {F(0), half}
        cuts_y.update((c-a*x)/b for a, b, c in lines if b)
        ys = sorted(y for y in cuts_y if 0 <= y <= half)
        for y0, y1 in zip(ys, ys[1:]):
            y = (y0+y1)/2
            ordered = sorted(sites, key=lambda p: (p[0]-x)**2+(p[1]-y)**2)
            observed.update(frozenset(ordered[:k]) for k in range(1, 10))
    best = [0]*10
    for subset in observed:
        best[len(subset)] = max(best[len(subset)], diagonal_score(subset))
    return best, len(observed)


def main():
    points, best, winning_masks = enum(32)
    # OEIS A348469, published by Sascha Kurz and Peter Munn.
    known = [0, 0, 0, 1, 1, 2, 3, 4, 6, 7, 8, 11, 13, 15, 17, 20,
             22, 25, 28, 32, 37, 40, 43, 47, 51, 56, 60, 65, 70, 75, 81, 88]
    assert best[1:] == known
    for n in range(1, 33):
        for mask in winning_masks[n]:
            subset = {p for i, p in enumerate(points) if mask & (1 << i)}
            assert len(subset) == n and diagonal_score(subset) == best[n]
    independent, count = transverse_cells()
    assert independent[1:] == best[1:10]
    print(f"Matched A348469 at n=1..32, recounted all winners by diagonals, "
          f"and checked {count} configurations from independent cells at n=1..9.")


if __name__ == '__main__':
    main()
