"""Exact-arithmetic reference search for maximum-square configurations.

The returned count always has an explicit n-point witness. The thin-annulus
theorem proves that it equals the unrestricted planar maximum for all
sufficiently large n. No numerical threshold for that conclusion is assumed.
"""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import isqrt, lcm

from annulus_dp import InadmissibleAnnulus, full_disk_count, optimize_annulus


def ceil_power(n, numerator, denominator):
    """Smallest integer k with k**denominator >= n**numerator."""
    target = n**numerator
    low, high = 0, 1
    while high**denominator < target:
        high *= 2
    while high-low > 1:
        middle = (low+high)//2
        if middle**denominator < target:
            low = middle
        else:
            high = middle
    return high


def origin_threshold(n):
    """Squared distance of the nth closest site to zero, counting ties."""
    extent = isqrt(n)+1
    squared = sorted(x*x+y*y for x in range(-extent, extent+1)
                     for y in range(-extent, extent+1))
    threshold = squared[n-1]
    assert threshold < (extent+1)**2
    return threshold


def search_windows(n, scales):
    """Cover the square torus up to its eight Euclidean lattice symmetries."""
    if scales in ("log", "frontier"):
        bits = (n+2).bit_length()
        radius_scale = isqrt(n-1)+1
        narrow_den, wide_den = bits**2, bits
        if scales == "frontier":
            # Ultimately these denominators have orders n^(1/6)/log(n)
            # and n^(1/6)/log(n)^2. The small-n floors keep widths usable.
            sixth = ceil_power(n, 1, 6)
            narrow_den = max(narrow_den, (sixth+bits-1)//bits)
            wide_den = max(wide_den, (sixth+bits**2-1)//bits**2)
        mesh = 8*narrow_den
        narrow = (radius_scale+narrow_den-1)//narrow_den
        wide = (radius_scale+wide_den-1)//wide_den
    elif scales == "power":
        mesh = 8*ceil_power(n, 1, 8)
        narrow, wide = ceil_power(n, 3, 8), ceil_power(n, 7, 16)
    else:
        raise ValueError("Unknown search scale")
    half = Fraction(1, 2)
    special = [(Fraction(0), Fraction(0)), (half, Fraction(0)),
               (Fraction(0), half), (half, half)]
    windows = {(center, wide) for center in special}
    for x in range(mesh//2+1):
        for y in range(x+1):
            center = (Fraction(x, mesh), Fraction(y, mesh))
            windows.add((center, narrow))
    return sorted(windows)


def select_window(center, threshold, half_width, n, include_nearest=True):
    """Return the strict core, closed outer shell and a feasible nearest set."""
    cx, cy = center
    denominator = lcm(cx.denominator, cy.denominator)
    ax, ay = int(cx*denominator), int(cy*denominator)
    inner, outer = threshold-half_width, threshold+half_width
    extent = isqrt(outer)+2
    bounds = range(-extent, extent+1)
    inner_scaled, outer_scaled = inner*denominator**2, outer*denominator**2
    core, ring, order = set(), set(), []
    for x in bounds:
        dx = x*denominator-ax
        for y in bounds:
            dy = y*denominator-ay
            distance = dx*dx+dy*dy
            if distance > outer_scaled:
                continue
            point = (x, y)
            if include_nearest:
                order.append((distance, point))
            if distance < inner_scaled:
                core.add(point)
            else:
                ring.add(point)
    nearest = None
    if len(order) >= n:
        nearest = {point for _, point in sorted(order)[:n]}
    return core, ring, nearest


def count_squares(points):
    """Count by completing unordered diagonals, independently of the DP."""
    count = 0
    for (x, y), (a, b) in combinations(points, 2):
        dx, dy = a-x, b-y
        double_x, double_y = x+a-dy, y+b+dx
        if double_x % 2 or double_y % 2:
            continue
        first = (double_x//2, double_y//2)
        second = (x+a-first[0], y+b-first[1])
        if first in points and second in points:
            count += 1
    if count % 2:
        raise AssertionError("Each nondegenerate square must have two diagonals")
    return count//2


def count_from_disk_core(center, core, selected):
    """Count core squares, then each remaining square by one shell diagonal."""
    count = full_disk_count(center, core)
    if count is None:
        raise AssertionError("Strict disk core failed the full-disk check")
    occupied = core | selected
    for p in selected:
        x, y = p
        for q in occupied:
            if p == q or (q in selected and q < p):
                continue
            a, b = q
            dx, dy = a-x, b-y
            double_x, double_y = x+a-dy, y+b+dx
            if double_x % 2 or double_y % 2:
                continue
            first = (double_x//2, double_y//2)
            second = (x+a-first[0], y+b-first[1])
            if first not in occupied or second not in occupied:
                continue
            if (first in selected and first < p) or (second in selected and second < p):
                continue
            count += 1
    return count


@dataclass
class Result:
    squares: int
    points: set
    windows: int
    admissible: int


def optimize_planar(n, scales="frontier"):
    """Search every window and return the best independently recounted witness."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("The cardinality must be a nonnegative integer")
    result = Result(0, {(x, 0) for x in range(n)}, 0, 0)
    if not n:
        return result
    threshold = origin_threshold(n)
    for center, half_width in search_windows(n, scales):
        result.windows += 1
        core, ring, nearest = select_window(center, threshold, half_width, n,
                                            include_nearest=scales != "frontier" or center == (0, 0))
        if nearest is not None:
            if scales == "frontier":
                # The origin alone supplies a cheap disk fallback; every other
                # frontier window is scored by the audited DP and its recount.
                nearest_count = (count_from_disk_core(center, core, nearest-core)
                                 if core <= nearest else 0)
            else:
                nearest_count = count_squares(nearest)
            if nearest_count > result.squares:
                result.squares, result.points = nearest_count, nearest
        required = n-len(core)
        if required < 0 or required > len(ring):
            continue
        try:
            candidates = optimize_annulus(center, core, ring, audit=True,
                                          required_size=required)
        except InadmissibleAnnulus:
            continue
        if required not in candidates:
            raise AssertionError("An admitted window lost a feasible cardinality")
        result.admissible += 1
        score, selected = candidates[required]
        if len(selected) != required or not selected <= ring:
            raise AssertionError("The DP returned an invalid shell selection")
        witness = core | selected
        actual = (count_from_disk_core(center, core, selected)
                  if scales == "frontier" else count_squares(witness))
        if actual != score or len(witness) != n:
            raise AssertionError("The independent square count disagrees")
        if actual > result.squares:
            result.squares, result.points = actual, witness
    return result


def check_small():
    # Exact unrestricted values of Kurz, Munn and van der Sanden for n <= 16.
    # https://oeis.org/A051602/a051602_2.pdf
    known = [0, 0, 0, 0, 1, 1, 2, 3, 4, 6, 7, 8, 11, 13, 15, 17, 20]
    for n, expected in enumerate(known):
        result = optimize_planar(n, scales="power")
        assert result.squares == expected, (n, result.squares, expected)
        assert len(result.points) == n and count_squares(result.points) == expected
        print(f"n={n}: {expected} squares; {result.admissible}/{result.windows} windows admitted")
    log_result = optimize_planar(9, scales="log")
    assert log_result.squares == 6 and log_result.admissible > 0
    print(f"n=9 logarithmic scales: {log_result.squares} squares; "
          f"{log_result.admissible}/{log_result.windows} windows admitted")
    frontier = optimize_planar(9)
    assert count_squares(frontier.points) == frontier.squares == 6 and frontier.admissible > 0
    print(f"n=9 frontier scales: {frontier.squares} squares; "
          f"{frontier.admissible}/{frontier.windows} windows admitted")
    # A finite, prescribed annulus at the 452-point exception. This check
    # establishes the best count within this window, not the global S(452).
    center = (Fraction(5, 16), Fraction(3, 8))
    core, ring, _ = select_window(center, origin_threshold(452), 3, 452)
    required = 452-len(core)
    candidates = optimize_annulus(center, core, ring, audit=True, required_size=required)
    score, selected = candidates[required]
    assert (len(core), len(ring), required) == (448, 18, 4)
    assert len(core | selected) == 452
    assert count_squares(core | selected) == count_from_disk_core(center, core, selected) == score == 18454
    print("452-point prescribed annulus: 18,454 squares; 448 core sites and 4 of 18 shell sites")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="?", help="number of planar points")
    parser.add_argument("--points", action="store_true", help="print the integer witness")
    parser.add_argument("--compare-disk", action="store_true",
                        help="compute the exact full-disk maximum with the ordered-bisector sweep")
    parser.add_argument("--check", action="store_true", help="compare small inputs to known exact counts")
    parser.add_argument("--scales", choices=["frontier", "log", "power"], default="frontier",
                        help="frontier for the sharpest asymptotic bound; power for quick small runs")
    args = parser.parse_args()
    if args.compare_disk and args.n is None:
        parser.error("--compare-disk requires a cardinality")
    if args.check:
        check_small()
    if args.n is None:
        if not args.check:
            parser.error("give a cardinality or --check")
        return
    if args.n < 0:
        parser.error("the cardinality must be nonnegative")
    result = optimize_planar(args.n, args.scales)
    print(f"{result.squares} squares on {args.n} points; "
          f"{result.admissible}/{result.windows} windows admitted")
    if args.points:
        print(sorted(result.points))
    if args.compare_disk:
        # Exact ordered-bisector comparator of @taylorbereiter with OpenAI Codex.
        from strict_disks import enum
        disk_max = enum(args.n)[1][args.n] if args.n else 0
        print(f"Planar witness {result.squares}; exact full-disk maximum {disk_max}.")
        if result.squares > disk_max:
            print(f"Certified exception at n={args.n}: this witness beats every full disk.")
        else:
            print(f"Inconclusive at n={args.n}: this witness does not exceed the disk maximum.")


if __name__ == "__main__":
    main()
