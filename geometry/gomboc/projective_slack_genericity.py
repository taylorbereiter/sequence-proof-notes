"""Exact slack-identity diagnostic on a cube and a tetrahedron. Standard library only."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import prod


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def verify(vertices, facets, tetrahedra, direction):
    # In both examples every tetrahedron has equal original volume.
    linear = [1 + dot(direction, x) for x in vertices]
    image = [tuple(xj / h for xj in x) for x, h in zip(vertices, linear)]
    weights = [1 / prod(linear[i] for i in tet) for tet in tetrahedra]
    coords = range(3)
    centroid = tuple(sum(w * sum(image[i][j] for i in tet) for w, tet in zip(weights, tetrahedra))
                     / (4 * sum(weights)) for j in coords)
    values = {}
    for f, q in enumerate(facets):
        image_normal = tuple(q[j] + direction[j] for j in coords)
        support = 1 - dot(image_normal, centroid)
        assert support > 0
        for i, x in enumerate(vertices):
            slack = 1 - dot(q, x)
            if not slack:
                continue
            assert slack > 0
            value = (1 - dot(image_normal, image[i])) / support
            assert value == slack / (linear[i] * support)
            values[f, i] = value
    return values


def main():
    cube = list(product((-1, 1), repeat=3))
    axes = [tuple(s if k == j else 0 for k in range(3)) for s in (-1, 1) for j in range(3)]
    tetrahedra = []
    for ordering in permutations(range(3)):
        x = [-1] * 3
        tet = [cube.index(tuple(x))]
        for coordinate in ordering:
            x[coordinate] = 1
            tet.append(cube.index(tuple(x)))
        tetrahedra.append(tet)
    perturbation = tuple(Q(a, 101) for a in (2, 3, 7))
    result = verify(cube, axes, tetrahedra, perturbation)
    assert len(set(result.values())) == len(result) == 24
    ordered = sorted(result.items(), key=lambda row: row[1])
    print('Cube: all 24 positive centered slacks distinct. Largest (facet, vertex), value:', ordered[-1])
    simplex = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    dual = [tuple(-j for j in x) for x in simplex]
    result = verify(simplex, dual, [(0, 1, 2, 3)], perturbation)
    assert len(result) == 4 and set(result.values()) == {4}
    print('Tetrahedron: all four positive centered slacks equal 4.')


if __name__ == '__main__':
    main()
