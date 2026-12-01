"""Verify geometry certificates for specified simultaneous arrows on ten corners."""

from functools import cache
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile
import json
import sys

from check_ordered_shadow_choices import PRIMAL_SHA, read_shapes


def index(i, j):
    a, b = sorted((i, j))
    return b * (b+1) // 2 + a


def equations(cfg, allowed):
    parents = [tuple(v for v in range(10) if mask & (1 << v)) for mask in cfg['diagram']]
    assert len(parents) == 10 and parents[0] == () and all(parents[1:])
    assert sum(map(len, parents)) == 14 and not any(i in row for i, row in enumerate(parents))
    @cache
    def paths_and_word(p):
        paths = [(0,)]
        for i in range(1, 10):
            branch = []
            while i:
                if i in branch:
                    return (), None
                branch.append(i)
                i = p[i-1]
            paths.append((0, *reversed(branch)))
        def word(v):
            return '(' + ''.join(sorted(word(j) for j, h in enumerate(p, 1) if h == v)) + ')'
        return paths, word(0)
    # Upper bounds for 8000 cos(pi/(d+1))^(d+1), as checked in the tree archive.
    cap = (0,0,1000,2000,2776,3375,3856,4248,4576,4850)
    family = [[(0,1),(index(i,i),-1)] for i in range(1,10)]
    angular = set()
    for p in product(*parents[1:]):
        paths, word = paths_and_word(p)
        assert word in allowed
        for i,j in combinations(range(10),2):
            w = max(set(paths[i]) & set(paths[j]), key=lambda v: len(paths[v]))
            d = len(paths[i]) + len(paths[j]) - 2*len(paths[w])
            angular.add((i,j,w,cap[d]))
    family.extend([[(index(i,j),8000),(index(w,w),c)] for i,j,w,c in sorted(angular)])
    for i in range(1,10):
        for j in range(10):
            if i == j:
                continue
            sign = 1
            if j not in parents[i]:
                alternative = list(parents[1:])
                alternative[i-1] = (j,)
                if all(paths_and_word(p)[1] in allowed for p in product(*alternative)):
                    continue
                sign = -1
            family.append([(index(i,j),sign),(index(i,i),-sign)])
    eq = []
    blocks = 1
    for h in cfg['centers']:
        assert h in range(10)
        slots = {}
        for i in range(10):
            if i == h:
                continue
            a = blocks
            blocks += 2
            slots[i] = a
            eq.extend([[(55*a+j,1),(55*(a+1)+j,1),(j,-1)] for j in range(55)])
        eq.extend([[(55*a+j,1) for a in slots.values()]+[(j,-3)] for j in range(55)])
        eq.extend([[(55*a+index(i,j),1) for i,a in slots.items()]+[(index(h,j),1)] for j in range(10)])
    ineq = [[(55*b+j,c) for j,c in row] for b in range(blocks) for row in family]
    return blocks, eq, ineq


def positive_definite(entries):
    matrix = [[entries[index(i,j)] for j in range(10)] for i in range(10)]
    previous = 1
    for k in reversed(range(10)):
        pivot = matrix[k][k]
        assert pivot > 0
        for j in range(k):
            for i in range(j+1):
                value, remainder = divmod(matrix[i][j]*pivot-matrix[i][k]*matrix[j][k], previous)
                assert remainder == 0
                matrix[i][j] = value
        previous = pivot


def verify(cfg, allowed):
    blocks, eq, ineq = equations(cfg, allowed)
    den = cfg['den']
    assert type(den) is int and den > 0 and len(cfg['pads']) == blocks
    residual = [0]*(55*blocks)
    residual[0] = -den
    for rows, weights, sign in ((eq,cfg['eq'],1),(ineq,cfg['ineq'],-1)):
        seen = set()
        for j,w in weights:
            assert type(j) is int and type(w) is int and j not in seen and 0 <= j < len(rows)
            assert sign == 1 or w >= 0
            seen.add(j)
            for col, coefficient in rows[j]:
                residual[col] += sign*w*coefficient
    worst = 0
    for b,pad in enumerate(cfg['pads']):
        assert type(pad) is int and pad >= 0
        r = residual[55*b:55*(b+1)]
        matrix = []
        rounding = 0
        for j in range(10):
            for i in range(j+1):
                c = r[index(i,j)]
                matrix.append(c+pad if i==j else c//2)
                if i!=j:
                    rounding += c%2
        positive_definite(matrix)
        worst = max(worst,10*pad+rounding)
    assert cfg['error'] == (1+9*len(cfg['centers']))*worst < den
    return blocks


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    allowed = read_shapes(Path(sys.argv[1]),'forty-six-survivors.json',PRIMAL_SHA)
    with ZipFile(Path(__file__).with_name('fourteen-arrow-obstructions.zip')) as packet:
        names = sorted(packet.namelist())
        assert names and all(n.endswith('.json') for n in names)
        diagrams = set()
        total = 0
        for name in names:
            cfg = json.loads(packet.read(name))
            key = tuple(cfg['diagram'])
            assert key not in diagrams
            diagrams.add(key)
            total += verify(cfg, allowed)
    print('Verified',len(diagrams),'fourteen-arrow obstructions and',total,'positive definite integer matrices.')
