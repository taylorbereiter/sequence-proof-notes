"""Second exact audit of the eight-face exclusion. Run with ordinary Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
from pathlib import Path
import json

from audit_dual import depth_constants
from replay_alternate import shape, labeled_tree, adjacency


def clipped(weights, box):
    """Edges of the box cut by sum(x)=3 have at most two varying coordinates."""
    size = len(box)
    points = set()
    for i, j in combinations(range(size), 2):
        fixed = [k for k in range(size) if k not in (i, j)]
        for ends in product(*(box[k] for k in fixed)):
            total = 3 - sum(ends)
            low = max(box[i][0], total - box[j][1])
            high = min(box[i][1], total - box[j][0])
            if low > high:
                continue
            # At fixed endpoints the depth inequality is slope*x_i >= demand.
            demand = 1 - sum(weights[k]*v for k,v in zip(fixed, ends)) - weights[j]*total
            slope = weights[i] - weights[j]
            if slope > 0:
                low = max(low, demand / slope)
            elif slope < 0:
                high = min(high, demand / slope)
            elif demand > 0:
                continue
            if low <= high:
                point = [0]*size
                for k, v in zip(fixed, ends):
                    point[k] = v
                for x in (low, high):
                    point[i], point[j] = x, total-x
                    points.add(tuple(point))
    return points


def alternatives(cell, size, tag, constants):
    if len(cell) == 1:
        yield cell[0], (), ()
        return
    name, apex, direction, certs = cell
    assert name == tag and 1 <= apex <= size
    assert len(direction) == size and all(type(g) is int for g in direction)
    others = [i for i in range(size+1) if i != apex]
    atoms = [(apex, first, second, small) for small in others
             for first, second in combinations([i for i in others if i != small], 2)]
    assert len(certs) == len(atoms)
    for atom, multipliers in zip(atoms, certs):
        coefficients = [0]*(size+1)
        for i, factor in zip(atom, constants):
            coefficients[i] = factor
        yield multipliers, direction, coefficients


def check(parents, params, point):
    """Polarize coordinate monomials; test trailing minors by symmetric Bareiss."""
    unit = lcm(*(x.denominator for x in point))
    weights = [int(w*unit) for w in point]
    n = len(weights)
    for multipliers, direction, alpha in params:
        # rows[i] is the coefficient vector of the linear form multiplying x_i.
        rows = [[0]*n for _ in range(n)]
        for i, (parent, mu) in enumerate(zip(parents, multipliers)):
            row = rows[i]
            row[i] = unit*mu
            if parent:
                row[parent-1] -= unit*mu
            else:
                for j,w in enumerate(weights):
                    row[j] += mu*w
        if alpha:
            right = [unit*a-alpha[0]*w for a,w in zip(alpha[1:],weights)]
            for g,row in zip(direction,rows):
                factor = multipliers[-1]*g
                for j,v in enumerate(right):
                    row[j] += factor*v
        upper = [[rows[i][j]+rows[j][i] for j in range(i,n)] for i in range(n)]
        prior = 1
        for last in reversed(range(n)):
            pivot = upper[last][0]
            assert pivot > 0, (parents, point, multipliers, last)
            column = [upper[i].pop() for i in range(last)]
            for i in range(last):
                row = upper[i]
                for k in range(last-i):
                    # Each entry is a determinant divided by its previous pivot.
                    row[k], remainder = divmod(pivot*row[k]-column[i]*column[i+k],prior)
                    assert remainder == 0
            prior = pivot


def main():
    assert __debug__, 'Use Python without -O'
    here = Path(__file__).resolve().parent
    expected = {shape(labeled_tree(code,8)) for code in product(range(8),repeat=6)}
    seen = set()
    cells = checks = 0
    for filename, grid, cap, tag, constants in [
            ('santalo8_hybrid.json',40,F(6,5),'dual',(5,6,6,3)),
            ('s111_8_hybrid_2_3.json',100,F(111,100),'cap111',(100,111,111,78))]:
        for key, top in json.loads((here/filename).read_bytes()).items():
            parents = tuple(map(int,key.split(',')))
            assert len(parents) == 7
            root = shape(adjacency(list(enumerate(parents,1)),8))
            assert root not in seen
            seen.add(root)
            coeff = depth_constants(parents)
            pending = [(top, [(F(0),cap)]*7)]
            while pending:
                cell, box = pending.pop()
                if len(cell) == 4 and type(cell[0]) is int:
                    i, split, left, right = cell
                    assert 0 <= i < 7
                    a,b = box[i]
                    cut = F(split,grid)
                    assert a < cut < b
                    pending.append((left,box[:i]+[(a,cut)]+box[i+1:]))
                    pending.append((right,box[:i]+[(cut,b)]+box[i+1:]))
                    continue
                points = clipped(coeff,box)
                if not cell:
                    assert not points
                    continue
                params = list(alternatives(cell,7,tag,constants))
                for m,g,alpha in params:
                    assert len(m) == 7+int(bool(alpha)) and all(type(x) is int and x >= 0 for x in m)
                for point in points:
                    check(parents,params,point)
                cells += int(bool(points))
                checks += len(points)*len(params)
        print(filename, len(seen), cells, checks, flush=True)
    assert seen == expected
    print('PASS: complete eight-node union, with',checks,'exact positivity checks.')


if __name__ == '__main__':
    main()
