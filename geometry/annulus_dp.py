"""Reference implementation of the four-quadrant annulus DP.

Inputs and comparisons are exact. The optional geometry audit exhaustively checks
the reduction for the supplied finite core and ring, including all exceptional
within-block squares. This file does not implement the asymptotic center search.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt, lcm


class InadmissibleAnnulus(ValueError):
    """The supplied window does not have the required block geometry."""


def square_patterns(core, ring):
    """Count squares by the exact subset of ring sites among their vertices."""
    points = set(core) | set(ring)
    patterns = Counter()
    for p in points:
        x, y = p
        for q in points:
            if not p < q:
                continue
            dx, dy = q[0]-x, q[1]-y
            r = (x-dy, y+dx)
            s = (q[0]-dy, q[1]+dx)
            if p < r and p < s and r in points and s in points:
                # p is the lexicographically least vertex. Among its neighbors
                # exactly one q yields the other by positive quarter-turn.
                patterns[frozenset(v for v in (p, q, r, s) if v in ring)] += 1
    return patterns


def full_disk_count(center, core):
    """Exact count by packed autocorrelation. Return None for a nondisk core."""
    if not core:
        return 0
    cx, cy = map(Fraction, center)
    den = lcm(cx.denominator, cy.denominator)
    ux, uy = int(den*cx), int(den*cy)
    limit = max((den*x-ux)**2+(den*y-uy)**2 for x, y in core)
    extent = isqrt(limit)
    count = 0
    for x in range(-((extent-ux)//den), (extent+ux)//den+1):
        dy = isqrt(limit-(den*x-ux)**2)
        count += (uy+dy)//den+(dy-uy)//den+1
    if count != len(core):
        return None

    xmin = min(x for x, y in core)
    ymin = min(y for x, y in core)
    width = max(x for x, y in core)-xmin+1
    height = max(y for x, y in core)-ymin+1
    stride = 2*width-1
    midpoint = (height-1)*stride+width-1
    # Each autocorrelation coefficient is at most len(core). Leaving full
    # bytes between polynomial coefficients prevents all arithmetic carries.
    slot_bytes = max(1, (count.bit_length()+7)//8)
    forward = bytearray((midpoint+1)*slot_bytes)
    reverse = bytearray(len(forward))
    for x, y in core:
        j = x-xmin+(y-ymin)*stride
        forward[j*slot_bytes] = 1
        reverse[(midpoint-j)*slot_bytes] = 1
    product = int.from_bytes(forward, 'little')*int.from_bytes(reverse, 'little')
    coefficients = product.to_bytes((2*midpoint+1)*slot_bytes, 'little')

    # Lens identity: 4S+N=2T-N*N_L+M_L, L=sqrt(2)*disk_radius,
    # T the ordered pair count truncated at L, M_L the integer disk moment.
    distance_limit = 2*limit//(den*den)
    largest = isqrt(distance_limit)
    pair_count, directions, moment = 0, 0, 0
    for dy in range(-largest, largest+1):
        max_dx = isqrt(distance_limit-dy*dy)
        directions += 2*max_dx+1
        moment += (2*max_dx+1)*dy*dy + max_dx*(max_dx+1)*(2*max_dx+1)//3
        if abs(dy) >= height:
            continue
        for dx in range(-min(max_dx, width-1), min(max_dx, width-1)+1):
            j = (midpoint+dx+dy*stride)*slot_bytes
            pair_count += int.from_bytes(coefficients[j:j+slot_bytes], 'little')
    numerator = 2*pair_count-count*directions+moment-count
    assert numerator % 4 == 0 and numerator >= 0
    return numerator//4


def annular_square_patterns(center, core, ring):
    """Enumerate all shell-incident squares by shell site and an adjacent site."""
    core_score = full_disk_count(center, core)
    if core_score is None:
        return square_patterns(core, ring)
    points = core | ring
    patterns = Counter({frozenset(): core_score})
    for p in ring:
        x, y = p
        for q in points:
            if p == q or (q in ring and q < p):
                continue
            dx, dy = q[0]-x, q[1]-y
            r, s = (x-dy, y+dx), (q[0]-dy, q[1]+dx)
            if r in points and s in points:
                required = frozenset(v for v in (p, q, r, s) if v in ring)
                if p == min(required):
                    patterns[required] += 1
    return patterns


def quadrant_and_slope(x, y):
    """Return the quadrant and the exact slope after reducing mod pi/2."""
    if x > 0 and y >= 0:
        return 0, Fraction(y, x)
    if y > 0 and x <= 0:
        return 1, Fraction(-x, y)
    if x < 0 and y <= 0:
        return 2, Fraction(-y, -x)
    if y < 0 and x >= 0:
        return 3, Fraction(x, -y)
    raise InadmissibleAnnulus("The center cannot belong to the candidate ring")


def annulus(center, inner_squared, outer_squared):
    """All sites inside the closed outer disk, split at the open inner disk."""
    cx, cy = map(Fraction, center)
    inner_squared, outer_squared = map(Fraction, (inner_squared, outer_squared))
    if not 0 < inner_squared <= outer_squared:
        raise ValueError("Require 0 < inner_squared <= outer_squared")
    extent = isqrt(outer_squared.numerator // outer_squared.denominator) + 2
    core, ring = set(), set()
    for x in range(cx.__floor__()-extent, cx.__floor__()+extent+1):
        for y in range(cy.__floor__()-extent, cy.__floor__()+extent+1):
            d2 = (x-cx)**2 + (y-cy)**2
            if d2 < inner_squared:
                core.add((x, y))
            elif d2 <= outer_squared:
                ring.add((x, y))
    return core, ring


def optimize_annulus(center, core, ring, audit=True, required_size=None):
    """Return each optimal score and one realizing ring subset, keyed by its size."""
    cx, cy = map(Fraction, center)
    den = lcm(cx.denominator, cy.denominator)
    ring = set(ring)
    if ring & core:
        raise ValueError("Core and ring must be disjoint")
    sites = sorted(ring)
    blocks = defaultdict(list)
    slopes, quadrants, vectors = {}, {}, {}
    for p in sites:
        x, y = int(den*(p[0]-cx)), int(den*(p[1]-cy))
        a, slope = quadrant_and_slope(x, y)
        blocks[slope].append(p)
        slopes[p], quadrants[p], vectors[p] = slope, a, (x, y)
    for block in blocks.values():
        if len({quadrants[p] for p in block}) != len(block):
            raise InadmissibleAnnulus("A reduced-angle block contains two points in one quadrant")

    patterns = annular_square_patterns(center, core, ring)
    local = defaultdict(dict)
    cross = Counter()
    for subset, multiplicity in patterns.items():
        if not subset:
            continue
        used_slopes = {slopes[p] for p in subset}
        if len(used_slopes) == 1:
            local[next(iter(used_slopes))][subset] = multiplicity
        elif len(subset) == 2:
            cross[subset] = multiplicity
        else:
            raise InadmissibleAnnulus("A square has at least three ring sites in multiple blocks")
    if audit:
        for p, q in combinations(sites, 2):
            if slopes[p] == slopes[q]:
                continue
            x, y = vectors[p]
            a, b = vectors[q]
            if cross[frozenset((p, q))] != (x*a+y*b > 0):
                raise InadmissibleAnnulus("An inter-block codegree differs from the acute-angle kernel")

    initial = (0, 0, 0)
    states = {initial: (patterns[frozenset()], None)}
    remaining = len(sites)
    for slope, block in sorted(blocks.items()):
        remaining -= len(block)
        choices = []
        for size in range(len(block)+1):
            for subset in combinations(block, size):
                chosen = frozenset(subset)
                internal = sum(mult for points, mult in local[slope].items() if points <= chosen)
                directions = tuple(quadrants[p] for p in subset)
                delta_x = int(0 in directions)-int(2 in directions)
                delta_y = int(1 in directions)-int(3 in directions)
                # Each new quadrant-a site sees old quadrants a and a+1.
                # Their sum is (T +/- X +/- Y)/2, for the two antipodal
                # count differences X=c0-c2, Y=c1-c3 and the total T.
                x_coefficient = sum(1 if a in (0, 3) else -1 for a in directions)
                y_coefficient = sum(1 if a in (0, 1) else -1 for a in directions)
                choices.append((internal, size, delta_x, delta_y,
                                x_coefficient, y_coefficient, subset))
        updated = {}
        for (total, x_difference, y_difference), (score, previous) in states.items():
            for internal, size, dx, dy, x_coefficient, y_coefficient, subset in choices:
                next_total = total+size
                if required_size is not None and not next_total <= required_size <= next_total+remaining:
                    continue
                twice_gain = size*total + x_coefficient*x_difference + y_coefficient*y_difference
                assert twice_gain % 2 == 0
                gain = twice_gain//2
                next_counts = (next_total, x_difference+dx, y_difference+dy)
                candidate = score + internal + gain
                if next_counts not in updated or candidate > updated[next_counts][0]:
                    # A node stores at most four sites and one reference. Paths
                    # share their prefixes without copying growing witness masks.
                    updated[next_counts] = (candidate, (previous, subset) if subset else previous)
        states = updated

    best = {}
    winners = {}
    for (size, _, _), (score, previous) in states.items():
        if required_size is not None and size != required_size:
            continue
        if size not in winners or score > winners[size][0]:
            winners[size] = (score, previous)
    for size, (score, previous) in winners.items():
        selected = set()
        while previous is not None:
            previous, subset = previous
            selected.update(subset)
        best[size] = (score, selected)
    return best


def exhaustive(center, inner_squared, outer_squared):
    core, ring = annulus(center, inner_squared, outer_squared)
    optimum = optimize_annulus(center, core, ring)
    patterns = square_patterns(core, ring)
    sites = sorted(ring)
    actual = {}
    for size in range(len(sites)+1):
        exact = max(sum(mult for points, mult in patterns.items() if points <= set(subset))
                    for subset in combinations(sites, size))
        score, witness = optimum[size]
        # Count by opposite diagonals, independent of the DP pattern counter.
        occupied = core | witness
        diagonals = 0
        for (x, y), (u, v) in combinations(occupied, 2):
            ax, ay = x+u-v+y, y+v+u-x
            bx, by = x+u+v-y, y+v-u+x
            if ax % 2 == 0 and ay % 2 == 0:
                if (ax//2, ay//2) in occupied and (bx//2, by//2) in occupied:
                    diagonals += 1
        assert diagonals % 2 == 0
        witness_score = diagonals//2
        assert exact == score == witness_score, (center, size, exact, score, witness_score)
        actual[size] = exact
    return len(core), len(ring), 1 << len(ring), actual


if __name__ == "__main__":
    cases = [
        ((0, 0), 25, 25),
        ((Fraction(1, 2), Fraction(1, 2)), Fraction(25, 2), Fraction(25, 2)),
        ((Fraction(1, 2), 0), Fraction(65, 4), Fraction(65, 4)),
        ((0, 0), Fraction(3481, 100), Fraction(3721, 100)),
        ((Fraction(1, 2), Fraction(1, 2)), Fraction(841, 36), Fraction(961, 36)),
        ((Fraction(1, 2), 0), Fraction(64, 9), Fraction(100, 9)),
        ((Fraction(1, 3), Fraction(1, 5)), Fraction(3969, 64), Fraction(4225, 64)),
        ((Fraction(7, 32), Fraction(3, 32)), Fraction(6241, 100), Fraction(6561, 100)),
    ]
    for center, inner, outer in cases:
        n, m, tested, values = exhaustive(center, inner, outer)
        print(f"center {center}, squared annulus [{inner}, {outer}], core {n}, "
              f"ring {m}, {tested} subsets, full score {values[m]}")
