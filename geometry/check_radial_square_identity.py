"""Independent integral enumeration of all squares and boundary incidences."""

from collections import Counter
from math import atan2


def square_sets(points):
    result = set()
    for x, y in points:
        for a, b in points:
            if (x, y) >= (a, b):
                continue
            dx, dy = a - x, b - y
            for vx, vy in [(-dy, dx), (dy, -dx)]:
                c = x + vx, y + vy
                d = a + vx, b + vy
                if c in points and d in points:
                    result.add(tuple(sorted(((a, b), (x, y), c, d))))
    return result


def main():
    cases = 0
    boundaries = 0
    partial_cases = 0
    for a in [0, 1]:
        squared_radii = {
            (x, y): (2 * x - a) ** 2 + (2 * y - a) ** 2
            for x in range(-7, 9) for y in range(-7, 9)
        }
        for q in sorted({r for r in squared_radii.values() if r <= 196}):
            sites = {p for p, r in squared_radii.items() if r <= q}
            shell = {p for p in sites if squared_radii[p] == q}
            squares = square_sets(sites)
            degrees = Counter(p for square in squares for p in square)
            n = len(sites)
            assert 4 * len(squares) == n * (n - 1) - sum(squared_radii[p] for p in sites)
            assert all(4 * degrees[p] == 2 * (n - 1) - q for p in shell)
            if q and len(shell) <= 12:
                sites_in_order = sorted(shell, key=lambda p: atan2(2 * p[1] - a, 2 * p[0] - a))
                bits = {p: 1 << j for j, p in enumerate(sites_in_order)}
                masks = Counter(sum(bits.get(p, 0) for p in square) for square in squares)
                maxima = Counter()
                arcs = {}
                for omitted in range(1 << len(shell)):
                    score = sum(count for mask, count in masks.items() if not mask & omitted)
                    k = omitted.bit_count()
                    maxima[k] = max(maxima[k], score)
                    if omitted == (1 << k) - 1:
                        arcs[k] = score
                    partial_cases += 1
                assert dict(maxima) == arcs
            cases += 1
            boundaries += len(shell)
    print(f'Checked {cases} full disks, {boundaries} boundary incidences, '
          f'and optimality over {partial_cases} partial-shell subsets exactly.')


if __name__ == '__main__':
    main()
