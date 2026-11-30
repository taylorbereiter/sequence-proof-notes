"""Audit the seven- and eight-vertex bounds using Prüfer codes and exact Schur complements."""
import heapq
import itertools
import json
from fractions import Fraction
from math import gcd
from functools import reduce
from pathlib import Path


def shape(neighbors, root=0, before=-1):
    return '(' + ''.join(sorted(shape(neighbors, v, root) for v in neighbors[root] if v != before)) + ')'


def labeled_tree(code, n):
    degree = [1 + code.count(i) for i in range(n)]
    leaves = [i for i, d in enumerate(degree) if d == 1]
    edges = []
    for interior in code:
        edges.append((heapq.heappop(leaves), interior))
        degree[interior] -= 1
        if degree[interior] == 1:
            heapq.heappush(leaves, interior)
    edges.append(tuple(leaves))
    return adjacency(edges, n)


def adjacency(edges, n):
    result = [[] for _ in range(n)]
    for a, b in edges:
        result[a].append(b)
        result[b].append(a)
    return result


def extreme_points(box):
    # Start from each box corner. Intersect each incident edge with sum(w)=3.
    for corner in itertools.product(*box):
        for j in range(len(box)):
            value = corner[j] + 3 - sum(corner)
            if box[j][0] <= value <= box[j][1]:
                yield tuple(value if k == j else t for k, t in enumerate(corner))


def check_leaf(parents, multipliers, weights, unit, tetra=None, direction=None):
    n = len(parents)
    assert len(multipliers) == n + int(tetra is not None)
    assert all(type(x) == int and x >= 0 for x in multipliers)
    numer = [int(unit * w) for w in weights]
    assert all(v == unit*w for v,w in zip(numer,weights))
    def form(values):
        root_value = -sum(x * w for x, w in zip(values, numer))
        scaled = [root_value, *(unit*x for x in values)]
        total = sum(a * x * (unit*x - scaled[p]) for a, x, p in zip(multipliers, values, parents))
        if tetra is not None:
            total += multipliers[-1]*sum(g*y for g,y in zip(direction,values))*sum(scaled[k] for k in tetra)
        return total
    basis = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    diag = [form(e) for e in basis]
    # Polarization gives twice the symmetric matrix. Reverse Schur complements
    # are multiplied by the positive pivot and divided by a common positive gcd.
    matrix = [[form([x + y for x,y in zip(e,f)]) - diag[i] - diag[j]
               for j,f in enumerate(basis)] for i,e in enumerate(basis)]
    while matrix:
        pivot = matrix[-1][-1]
        assert pivot > 0
        matrix = [[pivot*x - row[-1] * last for x, last in zip(row[:-1], matrix[-1][:-1])]
                  for row in matrix[:-1]]
        if matrix:
            common = reduce(gcd, (v for row in matrix for v in row)) or 1
            matrix = [[v//common for v in row] for row in matrix]


def replay(file, n=7, unit=16):
    assert __debug__, 'Run with Python assertions enabled'
    wanted = {shape(labeled_tree(code, n)) for code in itertools.product(range(n), repeat=n-2)}
    records = json.loads(Path(file).read_text())
    current = set()
    cells = tests = 0
    for key, record in records.items():
        parents = [int(v) for v in key.split(',')]
        tree = shape(adjacency([(i, p) for i, p in enumerate(parents, 1)], n))
        assert tree not in current
        current.add(tree)
        stack = [(record, [(Fraction(0), Fraction(1))] * (n-1))]
        while stack:
            node, box = stack.pop()
            if len(node) == 3:
                i, left, right = node
                a, b = box[i]
                mid = Fraction(((a + b) * unit) // 2, unit)
                assert a < mid < b
                stack.append((left, box[:i] + [(a, mid)] + box[i+1:]))
                stack.append((right, box[:i] + [(mid, b)] + box[i+1:]))
                continue
            corners = set(extreme_points(box))
            if not node:
                assert not corners
                continue
            cells += 1
            if len(node) == 1:
                options = [(None,None,node[0])]
            else:
                tag,apex,direction,multipliers = node
                assert tag=='direction' and 0 < apex < n
                assert len(direction)==n-1 and all(type(v)==int for v in direction)
                simplices = [tuple([apex,*rest]) for rest in itertools.combinations([i for i in range(n) if i!=apex],3)]
                assert len(simplices)==len(multipliers)
                options = [(t,direction,m) for t,m in zip(simplices,multipliers)]
            for t,direction,multipliers in options:
                for w in corners:
                    check_leaf(parents,multipliers,w,unit,t,direction)
                    tests += 1
    assert current == wanted
    print(f'PASS: Prüfer enumeration covers {len(current)} rooted shapes; {cells} cells and {tests} exact rational tests')


if __name__ == '__main__':
    import sys
    replay(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 7)
