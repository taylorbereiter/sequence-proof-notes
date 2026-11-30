"""Exact integer checks of the pair identity and the annular expansion terms."""
from itertools import combinations
from math import isqrt
from random import Random


def dist2(p):
    return p[0] * p[0] + p[1] * p[1]


def adjacent_corners(p, t, sign):
    a = sign * (p[1] - t[1])
    b = sign * (t[0] - p[0])
    return (p[0] + a, p[1] + b), (t[0] + a, t[1] + b)


def codegree(sites, p, t):
    if t == p:
        return 0
    count = 0
    for sign in (-1, 1):
        c, d = adjacent_corners(p, t, sign)
        count += c in sites and d in sites
    dx, dy = t[0] - p[0], t[1] - p[1]
    if (dx + dy) % 2 == 0:
        c = (p[0] + t[0] - dy) // 2, (p[1] + t[1] + dx) // 2
        d = (p[0] + t[0] + dy) // 2, (p[1] + t[1] - dx) // 2
        count += c in sites and d in sites
    return count


def all_squares(sites):
    result = set()
    for p, t in combinations(sites, 2):
        for sign in (-1, 1):
            c, d = adjacent_corners(p, t, sign)
            if c in sites and d in sites:
                result.add(tuple(sorted((p, t, c, d))))
    return result


def scores(sites, p):
    return sum(c in sites and d in sites
               for q in sites if q != p
               for c, d in [adjacent_corners(p, q, 1)])


def translated_disks():
    checked = 0
    for r4 in [0, 2, 4, 6, 9, 13, 17]:
        threshold = r4 * r4
        sides = {(a, b) for a in range(-7, 8) for b in range(-7, 8)
                 if 16 * (a*a + b*b) <= 2 * threshold}
        moment = sum(map(dist2, sides))
        for x4, y4 in [(0, 0), (2, 2), (0, 2), (1, 0), (1, 2), (3, 1)]:
            points = {(a, b) for a in range(-6, 7) for b in range(-6, 7)
                      if (4*a-x4)**2 + (4*b-y4)**2 <= threshold}
            pairs = sum((a-c, b-d) in sides for a, b in points for c, d in points)
            squares = len(all_squares(points))
            expected = 2 * pairs - len(points) * len(sides) + moment
            assert 4 * squares + len(points) == expected
            checked += 1
    print(f"Truncated-pair identity checked on {checked} translated disks, including ties and empty disks.")


def annular_degrees():
    tested, failures, max_distance2, max_score_error2 = 0, 0, 0, 0
    for r in [4, 9, 16, 28]:
        points = {(a, b) for a in range(-r, r+1) for b in range(-r, r+1)
                  if a*a + b*b <= r*r}
        band = [(a, b) for a in range(-r-1, r+2) for b in range(-r-1, r+2)
                if (r-1)**2 <= a*a + b*b <= (r+1)**2]
        for p in band:
            score2 = 2 * scores(points, p)
            prediction2 = len(points) - 1 - 2*dist2(p)
            err = abs(score2 - prediction2)
            max_score_error2 = max(max_score_error2, err)
            if dist2(p) == r*r:
                assert err == 0
            x, y = p
            orbit = [(x, y), (-y, x), (-x, -y), (y, -x)]
            for t in band:
                expected = int(p[0]*t[0] + p[1]*t[1] > 0)
                tested += 1
                if codegree(points, p, t) != expected:
                    failures += 1
                    distance2 = min((ox-t[0])**2 + (oy-t[1])**2 for ox, oy in orbit)
                    max_distance2 = max(max_distance2, distance2)
    # Observed finite bounds for width one. These two constants play no role in the proof.
    assert max_distance2 <= 36 and max_score_error2 <= 32
    print(f"{tested} annular codegrees; all {failures} angular exceptions had squared "
          f"distance at most {max_distance2} from a quarter turn. "
          f"Maximum doubled boundary-score error was {max_score_error2}.")


def edit_expansions():
    rng = Random(23)
    cases = 0
    for r in [3, 5, 7]:
        box = [(a, b) for a in range(-r-1, r+2) for b in range(-r-1, r+2)]
        old = {p for p in box if dist2(p) <= r*r}
        band = sorted(p for p in box if (r-1)**2 <= dist2(p) <= (r+1)**2)
        old_squares = all_squares(old)
        for _ in range(6):
            changes = rng.sample(band, 7)
            new = old.symmetric_difference(changes)
            sigma = {p: 1 if p in new else -1 for p in changes}
            gain = len(all_squares(new)) - len(old_squares)
            linear = sum(sigma[p]*scores(old, p) for p in changes)
            quadratic = sum(sigma[p]*sigma[t]*codegree(old, p, t)
                            for p, t in combinations(changes, 2))
            remainder = 0
            for square in all_squares(old | new):
                for size in [3, 4]:
                    for chosen in combinations(square, size):
                        if all(p in sigma for p in chosen) and all(p in old for p in square if p not in chosen):
                            product = 1
                            for p in chosen:
                                product *= sigma[p]
                            remainder += product
            assert gain == linear + quadratic + remainder
            cases += 1
    print(f"Verified all terms of the square count expansion on {cases} signed multi-edit configurations.")


if __name__ == "__main__":
    translated_disks()
    annular_degrees()
    edit_expansions()
