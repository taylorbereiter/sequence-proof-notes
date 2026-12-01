"""Exact examples of both polygon roofs in bounded-face-refinement.md."""
from collections import Counter


def dissection(n, triangles):
    boundary = list(range(n))
    pieces, cuts = [], []
    while len(boundary) > (3 if triangles else 4):
        if not triangles:
            piece = [boundary[-2], boundary[-1], boundary[0], boundary[1]]
            diagonal = (boundary[1], boundary[-2])
            boundary = boundary[1:-1]
        elif len(cuts) % 2 == 0:
            piece = [boundary[-1], boundary[0], boundary[1]]
            diagonal = (boundary[1], boundary[-1])
            boundary = boundary[1:]
        else:
            piece = [boundary[-2], boundary[-1], boundary[0]]
            diagonal = (boundary[0], boundary[-2])
            boundary = boundary[:-1]
        pieces.append(piece)
        cuts.append(diagonal)
    pieces.append(boundary)
    return pieces, cuts


def check(n, triangles):
    pieces, cuts = dissection(n, triangles)
    sides = Counter(tuple(sorted((piece[i-1], v))) for piece in pieces
                    for i, v in enumerate(piece))
    assert {e for e, count in sides.items() if count == 2} == set(cuts)
    assert {e for e, count in sides.items() if count == 1} == {
        tuple(sorted(((i-1) % n, i))) for i in range(n)}
    assert sum(sides.values()) == n + 2 * len(cuts)
    assert max(Counter(i for e in cuts for i in e).values(), default=0) <= (2 if triangles else 1)
    assert len(cuts) == (n-3 if triangles else (n-3)//2)
    assert all(3 <= len(piece) <= (3 if triangles else 4) for piece in pieces)
    # (t,t^2) are in strict convex position. The chord ab has signed affine
    # height t^2-(a+b)t+ab at this point. All values below are integers.
    def forms(t):
        return [(t-a)*(t-b) for a, b in cuts]
    values = [forms(t) for t in range(n)]
    heights = [-sum(abs(v) for v in row) for row in values]
    for piece in pieces:
        signs = []
        for j in range(len(cuts)):
            nonzero = [values[t][j] for t in piece if values[t][j]]
            assert nonzero and (min(nonzero) > 0 or max(nonzero) < 0)
            signs.append(1 if nonzero[0] > 0 else -1)
        for t, row in enumerate(values):
            support = -sum(sign*v for sign, v in zip(signs, row))
            assert support >= heights[t]
            assert (support == heights[t]) == (t in piece)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    for n in range(3, 65):
        for triangles in (False, True):
            check(n, triangles)
    print('Verified both subdivisions, degree bounds and exact roof supports for sizes 3 through 64.')
