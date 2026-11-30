"""Exact finite checks of the probability identities in the square-smoothing argument.

These discrete fixtures verify the identities and inequalities under smoothing.
The sharp planar integral and the asymptotic smoothing step are proved in the note.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def convolution(a, b):
    result = Counter()
    for x, weight in a.items():
        for y, other in b.items():
            result[add(x, y)] += weight*other
    return result


def tensor(a, b):
    return {x+y: u*v for x, u in a.items() for y, v in b.items()}


def shift_edge(edge):
    x, y, u, v = edge
    return (u, v, u-v+y, v+u-x)


def rotations(edge):
    edge1 = shift_edge(edge)
    edge2 = shift_edge(edge1)
    edge3 = shift_edge(edge2)
    assert shift_edge(edge3) == edge
    return edge, edge1, edge2, edge3


def symmetrize(a):
    result = Counter()
    for x, weight in a.items():
        for y in rotations(x):
            result[y] += weight/4
    return result


def sum_min_rotations(a):
    return sum(min(a.get(y, 0) for y in rotations(x)) for x in a)


def l1(a, b):
    return sum(abs(a.get(x, 0)-b.get(x, 0)) for x in a.keys() | b.keys())


def l2_squared(a, b):
    return sum((a.get(x, 0)-b.get(x, 0))**2 for x in a.keys() | b.keys())


def test_jitter():
    A = {(0,0), (1,0), (0,1), (1,1), (2,0)}
    mu = {x:F(1,len(A)) for x in A}
    edges = tensor(mu, mu)
    good = {e:p for e,p in edges.items() if all(r in edges for r in rotations(e))}
    assert sum(good.values()) == F(9,25)  # 5 zero edges and one square.
    triangular = {-1:F(1,4),0:F(1,2),1:F(1,4)}
    kernel = {(x,y):a*b for x,a in triangular.items() for y,b in triangular.items()}
    invariant = symmetrize(tensor(kernel,kernel))
    assert sum(invariant.values()) == 1
    for x, weight in invariant.items():
        assert all(invariant[r] == weight for r in rotations(x))
    density = convolution(edges, invariant)
    retained = convolution(good, invariant)
    assert sum(retained.values()) == sum(good.values())
    assert all(weight <= min(density.get(y,0) for y in rotations(x))
               for x,weight in retained.items())
    smoothed = convolution(mu, kernel)
    smoothed_again = convolution(smoothed, kernel)
    assert (l2_squared(mu,smoothed)+l2_squared(smoothed,smoothed_again)
            <= l2_squared(mu,{})-l2_squared(smoothed_again,{}))
    squared = tensor(smoothed,smoothed)
    actual = sum_min_rotations(density)
    model = sum_min_rotations(squared)
    assert abs(actual-model) <= 4*l1(density,squared)
    assert sum(retained.values()) <= actual
    print("Cyclic jitter, four domination bounds, and the squared-norm telescope passed.")


def test_layer_cake():
    for f0, f1, f2, f3 in product(range(5),repeat=4):
        mass = min(f0*f1, f1*f2, f2*f3, f3*f0)
        product_of_opposites = min(f0,f2)*min(f1,f3)
        integral = sum(s < f0 and s < f2 and t < f1 and t < f3
                       for s,t in product(range(4),repeat=2))
        assert mass == product_of_opposites == integral
    print("All 625 integer-valued four-vertex layer-cake fixtures passed.")


def test_label_classes():
    # The four directions of a long progression need not be equivalent.
    # In a four-cycle, the minimum over the directed edge capacities is sharp
    # at equal masses and the four starting directions give the factor 1/4.
    for a,b,c,d in product(range(9),repeat=4):
        assert 16*min(a*b,b*c,c*d,d*a) <= (a+b+c+d)**2
    point = (1,0)
    scaled = point
    for _ in range(4):
        x,y = scaled
        scaled = (x-y,x+y)
    assert scaled == (-4,0)
    print("All 6,561 orbit-capacity fixtures and the Gaussian rotation identity passed.")


if __name__ == "__main__":
    test_jitter()
    test_layer_cake()
    test_label_classes()
