"""Exact upper bounds for full lattice disks and explicit larger square counts.

Python 3.10 or later. All geometric comparisons, square counts and assertions
use integer or rational arithmetic. Run without arguments to check the table.
"""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import isqrt, lcm
from time import perf_counter


# n, center numerators and denominator, removed and added coordinates,
# parent count, greatest full-disk count, new count, swept selections.
CASES = {
    1221: ((5, 1, 24), (13, 15), (-5, -19), 135149, 135150, 135151, 354),
    2144: ((11, 8, 24), (-9, -24), (26, 6), 417088, 417088, 417089, 564),
    2145: ((11, 8, 24), (-22, -13), (26, 6), 417476, 417476, 417477, 561),
    3218: ((9, 8, 24), (-6, -31), (5, 32), 939976, 939976, 939978, 814),
    3342: ((6, 0, 24), (13, 30), (-6, -32), 1013850, 1013852, 1013853, 837),
}


def common_core_and_ring(n):
    bound = isqrt(n)+4
    points = [(x, y, x*x+y*y) for x in range(-bound, bound+1)
              for y in range(-bound, bound+1)]
    r2 = sorted(s for x, y, s in points)[n-1]
    assert bound > isqrt(r2)+2
    core, ring = [], []
    for x, y, s in points:
        # Boundary candidates satisfy (sqrt(r2)-sqrt(2))^2 <= s
        # <= (sqrt(r2)+sqrt(2))^2 when r2 >= 2.
        beyond = (s-r2-2)**2 > 8*r2
        if s > r2+2 and beyond:
            continue
        if r2 > 2 and s < r2+2 and beyond:
            core.append((x, y))
        else:
            ring.append((x, y, s))
    return core, ring


def bisector_segment(dx, dy, h):
    """Positive-length part of 2 dx x + 2 dy y = h in 0 <= y <= x <= 1/2."""
    ends = set()
    if dx:
        z = Fraction(h, 2*dx)
        if 0 <= z <= Fraction(1, 2):
            ends.add((z, Fraction(0)))
    if dx+dy:
        z = Fraction(h, 2*(dx+dy))
        if 0 <= z <= Fraction(1, 2):
            ends.add((z, z))
    if dy:
        z = Fraction(h-dx, 2*dy)
        if 0 <= z <= Fraction(1, 2):
            ends.add((Fraction(1, 2), z))
    if len(ends) == 2:
        return sorted(ends)
    return None


def full_selections(ring, required):
    """Encode strict n-nearest sets at all order-cell edges as ring bit masks."""
    limit = max(max(abs(x), abs(y)) for x, y, s in ring)
    denominator = 4*limit+4
    order = sorted(range(len(ring)), key=lambda i: ring[i][2]*denominator**2
                   - 2*ring[i][0]*denominator - 2*ring[i][1])
    selections = {sum(1 << i for i in order[:required])}
    for (i, (x, y, s)), (j, (a, b, t)) in combinations(enumerate(ring), 2):
        dx, dy, h = a-x, b-y, t-s
        if not min(0, dx, dx+dy) <= h <= max(0, dx, dx+dy):
            continue
        ends = bisector_segment(dx, dy, h)
        if not ends:
            continue
        (u, v), (w, z) = ends
        d, e = lcm(u.denominator, v.denominator), lcm(w.denominator, z.denominator)
        lx, ly, hx, hy = int(2*d*u), int(2*d*v), int(2*e*w), int(2*e*z)
        interior = 0
        events = {}
        for k, (xx, yy, ss) in enumerate(ring):
            if k in (i, j):
                continue
            lo = (ss-s)*d - lx*(xx-x) - ly*(yy-y)
            hi = (ss-s)*e - hx*(xx-x) - hy*(yy-y)
            if lo < 0 or (lo == 0 and hi < 0):
                interior |= 1 << k
            if lo*hi < 0:
                event = Fraction(lo*e, lo*e-hi*d)
                events[event] = events.get(event, 0) | (1 << k)
        both = (1 << i, 1 << j)
        if interior.bit_count() == required-1:
            selections.update(interior | bit for bit in both)
        for _, flips in sorted(events.items()):
            interior ^= flips
            if interior.bit_count() == required-1:
                selections.update(interior | bit for bit in both)
    return selections


def bitboard_frame(points):
    bound = max(max(abs(x), abs(y)) for x, y in points)
    stride = 4*bound+3
    codes = {(x, y): 1 << ((y+bound)*stride + x+bound) for x, y in points}
    offsets = []
    for dx in range(1, 2*bound+1):
        for dy in range(2*bound+1-dx):
            edge, rotated = dx+stride*dy, -dy+stride*dx
            offsets.append((edge, rotated, edge+rotated))
    return codes, offsets


def bitboard_count(board, offsets):
    return sum((board & (board >> a) & (board >> b) & (board >> c)).bit_count()
               for a, b, c in offsets)


def full_disk_maximum(n, core, ring):
    masks = full_selections(ring, n-len(core))
    points = core + [(x, y) for x, y, s in ring]
    codes, directions = bitboard_frame(points)
    base = sum(codes[p] for p in core)
    bits = [codes[x, y] for x, y, s in ring]
    best = 0
    for subset in masks:
        board = base
        while subset:
            low = subset & -subset
            board |= bits[low.bit_length()-1]
            subset ^= low
        assert board.bit_count() == n
        best = max(best, bitboard_count(board, directions))
    return best, len(masks)


def diagonal_count(points):
    """Count independently by completing opposite corners and dividing by two."""
    hits = 0
    for (x, y), (u, v) in combinations(points, 2):
        dx, dy = u-x, v-y
        a, b = x+u-dy, y+v+dx
        if a % 2 or b % 2:
            continue
        p = (a//2, b//2)
        if p in points and (x+u-p[0], y+v-p[1]) in points:
            hits += 1
    assert hits % 2 == 0
    return hits//2


def certify(n):
    (a, b, d), removed, added, parent_count, disk_max, new_count, swept = CASES[n]
    core, ring = common_core_and_ring(n)
    pts = core + [(x, y) for x, y, s in ring]
    ordered = sorted(pts, key=lambda p: (d*(p[0]**2+p[1]**2)-2*a*p[0]-2*b*p[1], -p[0], -p[1]))
    parent = set(ordered[:n])
    assert removed in parent and added not in parent
    witness = (parent - {removed}) | {added}
    assert len(witness) == n
    assert diagonal_count(parent) == parent_count
    assert diagonal_count(witness) == new_count
    actual, selected = full_disk_maximum(n, core, ring)
    assert actual == disk_max and selected == swept and new_count > actual
    print(f"n={n}: full disks {actual}, witness {new_count}, gap {new_count-actual}; "
          f"{len(core)} core sites, {len(ring)} ring sites, {selected} swept selections.", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="*", help="certified cardinalities to check")
    args = parser.parse_args()
    start = perf_counter()
    for n in args.n or CASES:
        if n not in CASES:
            parser.error(f"available cardinalities: {sorted(CASES)}")
        certify(n)
    print(f"Elapsed {perf_counter()-start:.1f} seconds.")
