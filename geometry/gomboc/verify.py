"""Verify a complete fixed-vertex exclusion with only Python's standard library.

Run: python verify.py cover7_16.json 7 16
Numbers in a leaf are positive integer multipliers for the shadow inequalities.
"""
import argparse
import itertools
import json
from pathlib import Path


def canonical_form(parent_list):
    children = [[] for _ in range(len(parent_list) + 1)]
    for vertex, parent in enumerate(parent_list, 1):
        if not 0 <= parent < vertex:
            raise ValueError("parent list must be topologically ordered")
        children[parent].append(vertex)
    def nested(vertex):
        return tuple(sorted(nested(child) for child in children[vertex]))
    return nested(0)


def cell_vertices(bounds, total):
    points = set()
    for free in range(len(bounds)):
        fixed = [i for i in range(len(bounds)) if i != free]
        for endpoints in itertools.product(*(bounds[i] for i in fixed)):
            point = [0] * len(bounds)
            for i, value in zip(fixed, endpoints):
                point[i] = value
            point[free] = total - sum(endpoints)
            if bounds[free][0] <= point[free] <= bounds[free][1]:
                points.add(tuple(point))
    return points


def integer_matrix(parents, multipliers, point, unit):
    n = len(parents)
    matrix = [[0] * n for _ in range(n)]
    for i, (p, mu) in enumerate(zip(parents, multipliers)):
        matrix[i][i] += 2 * unit * mu
        if p:
            matrix[i][p-1] -= unit * mu
            matrix[p-1][i] -= unit * mu
        else:
            for j in range(n):
                matrix[i][j] += mu * point[j]
                matrix[j][i] += mu * point[j]
    return matrix


def positive_definite(matrix):
    # Fraction-free symmetric elimination. Each new diagonal pivot equals
    # the next leading principal minor of the original symmetric matrix.
    divisor = 1
    while matrix:
        pivot = matrix[0][0]
        if pivot <= 0:
            return False
        next_matrix = []
        for i in range(1, len(matrix)):
            row = []
            for j in range(1, len(matrix)):
                numerator = pivot * matrix[i][j] - matrix[i][0] * matrix[0][j]
                quotient, remainder = divmod(numerator, divisor)
                if remainder:
                    raise ValueError("inexact determinant elimination")
                row.append(quotient)
            next_matrix.append(row)
        divisor, matrix = pivot, next_matrix
    return True


def verify_cover(parents, node, bounds, unit, counts):
    if len(node) == 3:
        k, left, right = node
        if type(k) != int or not 0 <= k < len(bounds):
            raise ValueError("invalid split coordinate")
        lo, hi = bounds[k]
        mid = (lo + hi) // 2
        if not lo < mid < hi:
            raise ValueError("empty split")
        left_bounds = list(bounds)
        right_bounds = list(bounds)
        left_bounds[k], right_bounds[k] = (lo, mid), (mid, hi)
        verify_cover(parents, left, left_bounds, unit, counts)
        verify_cover(parents, right, right_bounds, unit, counts)
        return
    points = cell_vertices(bounds, 3*unit)
    if not points and node == []:
        return
    if len(node) == 4 and node[0] == "direction":
        _, apex, gamma, certificates = node
        d = len(parents)
        if (type(apex) != int or not 0 < apex <= d or len(gamma) != d
                or any(type(g) != int for g in gamma)):
            raise ValueError("invalid second-apex direction")
        others = [i for i in range(d+1) if i != apex]
        triples = list(itertools.combinations(others, 3))
        if len(certificates) != len(triples):
            raise ValueError("missing second-apex certificate")
        for triple, mu in zip(triples, certificates):
            if len(mu) != d+1 or any(type(v) != int or v < 0 for v in mu):
                raise ValueError("invalid second-apex multipliers")
            tetrahedron = (apex,) + triple
            for point in points:
                matrix = integer_matrix(parents, mu[:-1], point, unit)
                q = [unit*int(j+1 in tetrahedron) for j in range(d)]
                if 0 in tetrahedron:
                    q = [a-b for a,b in zip(q,point)]
                for i in range(d):
                    for j in range(d):
                        matrix[i][j] += mu[-1]*(gamma[i]*q[j]+q[i]*gamma[j])
                if not positive_definite(matrix):
                    raise ValueError(f"indefinite for {parents}, {point}, {triple}")
            counts[1] += len(points)
        counts[0] += 1
        return
    if len(node) != 1 or len(node[0]) != len(parents):
        raise ValueError("incomplete cell")
    if any(type(mu) != int or mu <= 0 for mu in node[0]):
        raise ValueError("invalid multiplier")
    for point in points:
        matrix = integer_matrix(parents, node[0], point, unit)
        if not positive_definite(matrix):
            raise ValueError(f"indefinite for {parents}, {point}")
    counts[0] += 1
    counts[1] += len(points)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("vertices", type=int)
    parser.add_argument("unit", type=int)
    args = parser.parse_args()
    d = args.vertices - 1
    # Every rooted tree can be labeled in topological order from zero.
    # Scanning all such labeled parent lists gives every abstract rooted tree.
    expected = {canonical_form(p) for p in itertools.product(*(range(i) for i in range(1,d+1)))}
    supplied = {}
    for key, tree in json.loads(args.file.read_text()).items():
        parents = tuple(int(x) for x in key.split(','))
        if len(parents) != d:
            raise ValueError("wrong tree size")
        shape = canonical_form(parents)
        if shape in supplied:
            raise ValueError("repeated tree")
        supplied[shape] = (parents, tree)
    if supplied.keys() != expected:
        raise ValueError(f"coverage failure: {len(supplied)} of {len(expected)}")
    counts = [0, 0]
    for parents, tree in supplied.values():
        verify_cover(parents, tree, [(0,args.unit)]*d, args.unit, counts)
    print(f"PASS: {len(expected)} rooted trees, {counts[0]} certified cells, "
          f"{counts[1]} positive definite integer matrices.")


if __name__ == "__main__":
    main()
