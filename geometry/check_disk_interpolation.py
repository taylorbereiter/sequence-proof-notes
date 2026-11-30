"""Exact finite checks of signed-power interpolation between lattice disks."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor, isqrt


def power(p, disk):
    x, y, radius_squared = disk
    return (p[0] - x) ** 2 + (p[1] - y) ** 2 - radius_squared


def interpolated_disk(start, end, t):
    x, y, a = start
    u, v, b = end
    return ((1-t)*x + t*u, (1-t)*y + t*v,
            (1-t)*a + t*b - t*(1-t)*((x-u)**2 + (y-v)**2))


def test_box(start, end):
    # Every nonpositive affine power is nonpositive at some endpoint.
    # This box contains both endpoint disks, including their boundaries.
    a = max(start[2], end[2])
    margin = isqrt(floor(a)) + 2
    return [(x, y)
            for x in range(floor(min(start[0], end[0])) - margin,
                           ceil(max(start[0], end[0])) + margin + 1)
            for y in range(floor(min(start[1], end[1])) - margin,
                           ceil(max(start[1], end[1])) + margin + 1)]


def squares(points):
    """Enumerate squares as equal, perpendicular diagonals with one midpoint."""
    diagonals = defaultdict(list)
    result = set()
    for p, q in combinations(points, 2):
        x, y = q[0] - p[0], q[1] - p[1]
        key = (p[0] + q[0], p[1] + q[1], x*x + y*y)
        for r, s, a, b in diagonals[key]:
            if a*x + b*y == 0:
                result.add(frozenset((p, q, r, s)))
        diagonals[key].append((p, q, x, y))
    return result


def score(p, points):
    """Count the three occupied partners of a possibly unoccupied site."""
    total = 0
    for q in points:
        if q == p:
            continue
        dx, dy = q[0] - p[0], q[1] - p[1]
        if (dx + dy) % 2:
            continue
        a = ((p[0]+q[0]-dy)//2, (p[1]+q[1]+dx)//2)
        b = ((p[0]+q[0]+dy)//2, (p[1]+q[1]-dx)//2)
        total += a in points and b in points
    return total


def lens_score(p, disk, box):
    """Count parity-compatible diagonals in the two closed boundary caps."""
    x, y, a = disk
    vx, vy = p[0] - x, p[1] - y
    assert vx*vx + vy*vy == a
    total = 0
    for q in box:
        if q == p or (p[0] + p[1] - q[0] - q[1]) % 2:
            continue
        wx, wy = q[0] - x, q[1] - y
        if (wx-vy)**2 + (wy+vx)**2 <= 2*a and (wx+vy)**2 + (wy-vx)**2 <= 2*a:
            total += 1
    return total


def check_path(start, end):
    box = test_box(start, end)
    initial = {p for p in box if power(p, start) < 0}
    target = {p for p in box if power(p, end) < 0}
    events = defaultdict(set)
    for p in box:
        a, b = power(p, start), power(p, end)
        assert a != 0 and b != 0
        if a*b < 0:
            events[a/(a-b)].add(p)
    switched = set().union(*events.values())
    assert switched == initial ^ target
    assert sum(map(len, events.values())) == len(switched)

    times = sorted(events)
    largest = max((len(sites) for sites in events.values()), default=0)
    mixed = sum(bool(sites & initial) and bool(sites & target) for sites in events.values())
    checks = 0
    for order in ('add first', 'remove first', 'coordinate order'):
        current = initial.copy()
        current_squares = squares(current)
        for j, t in enumerate(times):
            disk = interpolated_disk(start, end, t)
            values = {p: power(p, disk) for p in box}
            assert all(a == (1-t)*power(p, start) + t*power(p, end)
                       for p, a in values.items())
            interior = {p for p, a in values.items() if a < 0}
            boundary = {p for p, a in values.items() if a == 0}
            assert boundary == events[t]
            closed = interior | boundary
            closed_squares = squares(closed)
            before = (times[j-1] if j else F(0)) / 2 + t/2
            after = (times[j+1] if j+1 < len(times) else F(1)) / 2 + t/2
            preceding_disk = interpolated_disk(start, end, before)
            following_disk = interpolated_disk(start, end, after)
            assert current == {p for p in box if power(p, preceding_disk) < 0}
            assert interior <= current <= closed
            if order == 'coordinate order':
                ordered = sorted(boundary)
            else:
                ordered = sorted(boundary, key=lambda p: (p in initial, p),
                                 reverse=(order == 'remove first'))
            for p in ordered:
                full_score = lens_score(p, disk, box)
                assert full_score == sum(p in s for s in closed_squares)
                assert full_score == score(p, closed)
                weak_score = score(p, current)
                assert 0 <= full_score - weak_score <= 3*len((closed-current)-{p})
                adding = p not in current
                assert adding == (p in target)
                current.symmetric_difference_update({p})
                assert interior <= current <= closed
                next_squares = squares(current)
                gained_or_lost = next_squares ^ current_squares
                assert all(p in s for s in gained_or_lost)
                assert len(gained_or_lost) == weak_score
                assert len(next_squares)-len(current_squares) == (weak_score if adding else -weak_score)
                current_squares = next_squares
                checks += 1
            assert current == {p for p in box if power(p, following_disk) < 0}
        assert current == target and current_squares == squares(target)
    return len(times), len(switched), largest, mixed, checks


def main():
    disk = lambda x, y, a: (F(x), F(y), F(a))
    small, large = disk(0, 0, '1/2'), disk(0, 0, '29/2')
    paths = [
        ('expand', small, large), ('shrink', large, small),
        ('horizontal', disk('-1/3', 0, '46/9'), disk('1/3', 0, '46/9')),
        ('diagonal', disk('-1/5', '-1/5', '127/25'), disk('1/5', '1/5', '127/25')),
        ('generic', disk('1/7', '2/11', '23/3'), disk('3/8', '-1/6', '27/2')),
        ('stationary', small, small),
    ]
    total = 0
    for name, start, end in paths:
        events, switches, largest, mixed, checks = check_path(start, end)
        if name in ('horizontal', 'diagonal'):
            assert largest >= 4 and mixed >= 1
        if name == 'stationary':
            assert events == switches == checks == 0
        total += checks
        print(f'{name}: {events} event times, {switches} switched sites, '
              f'largest tie {largest}, {mixed} mixed events')
    print(f'Checked {total} individual edits over three orders per path.')


if __name__ == '__main__':
    main()
