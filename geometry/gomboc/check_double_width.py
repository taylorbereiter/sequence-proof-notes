"""Rebuild the opposite-width classification from the pinned 17-edge census."""

import argparse
from collections import Counter
from fractions import Fraction as Q
import gzip
from hashlib import sha256
import json
from functools import lru_cache
from math import cos, factorial, pi
from pathlib import Path
from zipfile import ZipFile


ARCHIVE = 'gomboc-peak-path-joint-census.zip'
DIGEST = '38b395e1e8ce4debdb980631169dc1de5beca8ea58cf8ce399330bca1041d108'


@lru_cache(None)
def extent(m, n):
    """Rational lower bound for the opposite extent with branch depths m,n.

    Only the choice of an integer trial angle uses floating point. The bound
    for that angle is then proved with rational Taylor arithmetic.
    """
    assert 3 <= m <= 9 and 0 <= n <= m
    if m == 6 and n <= 2:
        return Q(64, 27)
    def cos_bound(fraction, upper):
        assert 0 <= fraction <= Q(1, 2)
        if fraction == Q(1, 2):
            return Q(0)
        x = Q(314159 if upper else 314160, 100000) * fraction
        last = 6 if upper else 7
        return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(last+1))
    base = cos_bound(Q(1, m), True)**m
    if n:
        def objective(k):
            theta = pi*k/(1000*m)
            long = cos((pi+theta)/(m+1))**(m+1)
            short = cos((pi-theta)/(n+1))**(n+1)
            return max(long, short)/cos(theta)
        k = min(range(1001), key=objective)
        turn = Q(k, 1000*m)
        c = cos_bound(turn, False)
        long = cos_bound((1+turn)/(m+1), True)**(m+1)
        short = cos_bound((1-turn)/(n+1), True)**(n+1)
        base = max(base, long/c, short/c)
    return Q(10**6 // base, 10**6)


def rooted_shape(tree, root):
    def walk(v, parent):
        children = [walk(w, v) for w in tree[v] if w != parent]
        return '(' + ''.join(sorted(word for word, _ in children)) + ')', 1 + max(
            (depth for _, depth in children), default=0)
    children = [walk(v, root) for v in tree[root]]
    word = '(' + ''.join(sorted(w for w, _ in children)) + ')'
    assert word.count('(') == len(tree)
    return word, tuple(sorted((d for _, d in children), reverse=True))


def recount(archive):
    assert sha256(archive.read_bytes()).hexdigest() == DIGEST
    with ZipFile(archive) as z:
        atlas = json.loads(z.read('atlas.json'))
        rows = json.loads(gzip.decompress(z.read('remaining.json.gz')))
        pinned = {(p, f): n for p, f, n in json.loads(z.read('pairings.json'))}
    groups, pairs = Counter(), Counter()
    for layout, table in rows.items():
        faces = atlas[int(layout)]
        sides = {}
        for index, face in enumerate(faces):
            for i, a in enumerate(face):
                # The source numbers edges in forward cyclic traversal.
                outgoing = tuple(sorted((a, face[(i+1) % len(face)])))
                sides.setdefault(outgoing, []).append(index)
        assert len(sides) == 17 and all(len(v) == 2 for v in sides.values())
        for mask, peak, rest_mask in table:
            vertex, facet = [[] for _ in range(10)], [[] for _ in range(9)]
            for j, ((a, b), (f, g)) in enumerate(sides.items()):
                graph, v, w = (vertex, a, b) if mask >> j & 1 else (facet, f, g)
                graph[v].append(w)
                graph[w].append(v)
            primal_word, primal_arms = rooted_shape(vertex, peak)
            for rest in range(9):
                if not rest_mask >> rest & 1:
                    continue
                polar_word, polar_arms = rooted_shape(facet, rest)
                pairs[primal_word, polar_word] += 1
                if polar_arms == (8,):
                    assert primal_arms in ((6, 3), (5, 4))
                    groups[polar_arms, primal_arms] += 1
                else:
                    assert polar_arms in ((7, 1), (6, 1), (6, 2))
                    groups[polar_arms, ()] += 1
    assert len(rows) == 519 and len(pairs) == 112 and pairs == pinned
    assert groups == {((7, 1), ()): 29642, ((6, 1), ()): 26468,
                      ((6, 2), ()): 18468, ((8,), (6, 3)): 76,
                      ((8,), (5, 4)): 40}
    assert sum(groups.values()) == 74694
    print('PASS: 74,694 assignments, 519 layouts, 112 tree pairs')
    for key, n in sorted(groups.items()):
        print('face branches', key[0], 'corner branches' if key[1] else '',
              key[1] or '', n)


def constants():
    def atan_bounds(a):
        terms = [Q((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(8)]
        return sum(terms), sum(terms[:-1])
    lo5, hi5 = atan_bounds(5)
    lo239, hi239 = atan_bounds(239)
    pi_lo = 16*lo5 - 4*hi239
    pi_hi = 16*hi5 - 4*lo239
    assert Q(314159, 100000) < pi_lo < pi_hi < Q(314160, 100000)
    x = Q(314159, 700000)
    cos_up = sum((-1)**i * x**(2*i) / factorial(2*i) for i in range(5))
    assert 40 > 83*cos_up**7
    assert 81 > 64               # (sqrt(3)/2)^8 > 1/4
    assert 3**7 > 2**11          # (sqrt(3)/2)^7 > (sqrt(2)/2)^3
    assert extent(5, 1) > Q(72, 25)
    assert extent(6, 3) > Q(83, 40) and extent(5, 4) > Q(83, 40)
    print('PASS: sec(pi/7)^7 > 83/40')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    assert __debug__
    constants()
    recount(args.archive / ARCHIVE if args.archive.is_dir() else args.archive)
