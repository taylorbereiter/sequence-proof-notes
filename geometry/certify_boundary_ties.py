"""Check the extra arbitrary boundary choices at the full-disk exceptions.

Keep beside certify_more_disk_exceptions.py. Uses only the Python standard
library. Every cross-block pair and every local square weight is audited.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, lcm
from sys import argv
from time import perf_counter

from certify_more_disk_exceptions import (CASES, bisector_segment, bitboard_count,
                                         bitboard_frame, common_core_and_ring)


def nonconsecutive_candidates(ring, required):
    circles = {}

    def save(base, tied, center):
        need = required-base.bit_count()
        if 2 <= need <= tied.bit_count()-2:
            circles[base, tied] = center

    def corner(x, y):
        values = [s-2*x*a-2*y*b for a, b, s in ring]
        cutoff = sorted(values)[required-1]
        save(sum(1 << k for k, v in enumerate(values) if v < cutoff),
             sum(1 << k for k, v in enumerate(values) if v == cutoff), (x, y))

    for x, y in [(0, 0), (Fraction(1, 2), 0), (Fraction(1, 2), Fraction(1, 2))]:
        corner(x, y)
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
        interior, equal_lo, equal_hi = 0, 0, 0
        events = {}
        for k, (xx, yy, ss) in enumerate(ring):
            if k in (i, j):
                continue
            lo = (ss-s)*d - lx*(xx-x) - ly*(yy-y)
            hi = (ss-s)*e - hx*(xx-x) - hy*(yy-y)
            if lo < 0 or (lo == 0 and hi < 0):
                interior |= 1 << k
            if lo == 0:
                equal_lo |= 1 << k
            if hi == 0:
                equal_hi |= 1 << k
            if lo*hi < 0:
                event = Fraction(lo*e, lo*e-hi*d)
                events[event] = events.get(event, 0) | (1 << k)
        pair = (1 << i) | (1 << j)
        save(interior & ~equal_lo, equal_lo | pair, (u, v))
        for q, flips in sorted(events.items()):
            if flips.bit_count() >= 2:
                base = interior & ~flips
                if 2 <= required-base.bit_count() <= flips.bit_count():
                    save(base, flips | pair, (u+q*(w-u), v+q*(z-v)))
            interior ^= flips
        save(interior & ~equal_hi, equal_hi | pair, (w, z))
    return circles


def quadrant_slope(x, y):
    if x > 0 and y >= 0:
        return 0, y/x
    if y > 0 and x <= 0:
        return 1, -x/y
    if x < 0 and y <= 0:
        return 2, y/x
    assert y < 0 and x >= 0
    return 3, x/-y


def tie_maximum(core, boundary, center, required, codes, directions):
    base_score = bitboard_count(sum(codes[p] for p in core), directions)
    points = core | set(boundary)
    indices = {p: i for i, p in enumerate(boundary)}
    patterns = Counter()
    for i, (x, y) in enumerate(boundary):
        for a, b in points:
            dx, dy = a-x, b-y
            if not (dx or dy):
                continue
            r, s = (x-dy, y+dx), (a-dy, b+dx)
            if r not in points or s not in points:
                continue
            ids = [i] + [indices[q] for q in ((a, b), r, s) if q in indices]
            if i == min(ids):
                patterns[sum(1 << k for k in ids)] += 1
    cx, cy = map(Fraction, center)
    vec = [(x-cx, y-cy) for x, y in boundary]
    angles = [quadrant_slope(*p) for p in vec]
    blocks = defaultdict(list)
    for i, (q, remainder) in enumerate(angles):
        blocks[remainder].append((i, q))
    local = defaultdict(Counter)
    for mask, weight in patterns.items():
        used = {angles[i][1] for i in range(len(boundary)) if mask >> i & 1}
        if len(used) == 1:
            local[used.pop()][mask] = weight
        else:
            assert mask.bit_count() == 2, (center, [boundary[i] for i in range(len(boundary)) if mask >> i & 1], used)
    for i, j in combinations(range(len(boundary)), 2):
        if angles[i][1] != angles[j][1]:
            x, y = vec[i]
            a, b = vec[j]
            assert patterns[(1 << i) | (1 << j)] == int(x*a+y*b > 0)

    states = {(0, 0, 0, 0): base_score}
    remaining = len(boundary)
    for remainder, block in sorted(blocks.items()):
        assert len(set(q for i, q in block)) == len(block) <= 4
        remaining -= len(block)
        options = []
        for m in range(1 << len(block)):
            selected = [(i, q) for l, (i, q) in enumerate(block) if m >> l & 1]
            mask = sum(1 << i for i, q in selected)
            gain = sum(w for p, w in local[remainder].items() if p & ~mask == 0)
            options.append(([q for i, q in selected], gain))
        fresh = {}
        for old, score in states.items():
            for directions_used, gain in options:
                occupied = sum(old)+len(directions_used)
                if not occupied <= required <= occupied+remaining:
                    continue
                c = list(old)
                total = score+gain
                for q in directions_used:
                    total += old[q]+old[(q+1) % 4]
                    c[q] += 1
                key = tuple(c)
                if key not in fresh or total > fresh[key]:
                    fresh[key] = total
        states = fresh
    return max(states.values())


def verify(n):
    base, ring = common_core_and_ring(n)
    required = n-len(base)
    circles = nonconsecutive_candidates(ring, required)
    sites = [(x, y) for x, y, s in ring]
    codes, directions = bitboard_frame(base+sites)
    weak, largest, selections = CASES[n][4], 0, 0
    for (interior, tied), center in circles.items():
        core = set(base) | {p for i, p in enumerate(sites) if interior >> i & 1}
        boundary = [p for i, p in enumerate(sites) if tied >> i & 1]
        k = n-len(core)
        assert k >= 2 and len(boundary)-k >= 2
        largest = max(largest, len(boundary))
        selections += comb(len(boundary), k)
        weak = max(weak, tie_maximum(core, boundary, center, k, codes, directions))
    print(f"n={n}: {len(circles)} additional tie circles, {selections} boundary choices, "
          f"largest shell {largest}, weak maximum {weak}, witness {CASES[n][5]}.", flush=True)
    assert weak == CASES[n][4] and weak < CASES[n][5]


if __name__ == "__main__":
    start = perf_counter()
    for cardinality in map(int, argv[1:]) if argv[1:] else CASES:
        verify(cardinality)
    print(f"Elapsed {perf_counter()-start:.1f} seconds.")
