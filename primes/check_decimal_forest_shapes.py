"""Exact modular and small-prime certificates for the decimal tree shape results."""

from functools import cache
from itertools import combinations, product
from math import gcd, isqrt


DIGITS = (1, 3, 7, 9)
TEST_PRIMES = (11, 13, 17, 19, 23, 29, 31)


def prune_height(modulus, arity):
    levels = [{r for r in range(modulus) if gcd(r, modulus) == 1}]
    while levels[-1]:
        previous = levels[-1]
        current = {
            r for r in previous
            if sum((10*r+d) % modulus in previous for d in DIGITS) >= arity
        }
        levels.append(current)
        if current == previous:
            break
    return levels


@cache
def word_trees(prefix, root_residue, height):
    value = (10**len(prefix)*root_residue + int(prefix or '0')) % 21
    if gcd(value, 21) != 1:
        return ()
    if height == 0:
        return ((prefix,),)
    available = [word_trees(prefix + str(d), root_residue, height-1) for d in DIGITS]
    return tuple((prefix,) + left + right
                 for a, b in combinations(available, 2)
                 for left, right in product(a, b))


@cache
def forbidden_residue(w, prime):
    # L_w(x) = 10^length x + value. Its unique zero is coded by one bit.
    return 1 << ((-int(w or '0')*pow(10, -len(w), prime)) % prime)


def covering_prime(words):
    for p in TEST_PRIMES:
        forbidden = 0
        for w in words:
            forbidden |= forbidden_residue(w, p)
        if forbidden == (1 << p) - 1:
            return p
    return None


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def actual_height(n, depth_limit):
    if depth_limit == 0:
        return 0
    heights = sorted((actual_height(10*n+d, depth_limit-1)
                      for d in DIGITS if is_prime(10*n+d)), reverse=True)
    return 1 + heights[1] if len(heights) >= 2 else 0


WITNESSES = {
    1: (53,),
    2: (11,),
    3: (173, 283),
    4: (97, 263, 491, 2503),
    5: (17, 71, 157, 277, 1123, 1879, 7237, 11587, 66643),
    6: (47, 149, 193, 223, 227, 239, 257, 293, 433, 1093, 1811, 2857, 6793,
        9157, 16741, 25933, 59167, 110083, 359041),
    7: (29, 181, 229, 439, 631, 691, 769, 1471, 1907, 2053, 2269, 2753,
        2791, 3271, 3301, 3361, 4243, 4639, 5113, 6379, 6529, 6637, 7883,
        9277, 10501, 11047, 11527, 15739, 17029, 17167, 24799, 26849,
        27127, 44683, 58921, 59467, 117541, 145441, 213613, 245653, 293311,
        343771, 800587, 1021387, 4375669),
}


def add_leaf(tree):
    if len(tree) < 4:
        yield tuple(sorted(tree + ((),)))
    for i, child in enumerate(tree):
        for enlarged in add_leaf(child):
            yield tuple(sorted(tree[:i] + (enlarged,) + tree[i+1:]))


def reconstruct(q, depth=0):
    assert depth < 7
    children = [10*q+d for d in DIGITS if is_prime(10*q+d)]
    return tuple(sorted(reconstruct(child, depth+1) for child in children))


def check_small_shapes():
    possible = {()}
    for size, roots in WITNESSES.items():
        assert all(p >= 11 and is_prime(p) for p in roots)
        observed = {reconstruct(p) for p in roots}
        assert len(observed) == len(roots)
        assert observed == possible
        print(f"{size} vertices: all {len(possible)} shapes attained")
        possible = {larger for old in possible for larger in add_leaf(old)}


def main():
    check_small_shapes()
    levels = prune_height(21, 2)
    print("Binary residue levels modulo 21:", [sorted(level) for level in levels])
    assert [len(level) for level in levels] == [12, 10, 7, 4, 1, 0]
    assert levels[4] == {16}
    print("Small exceptional roots:", [(p, actual_height(p, 5)) for p in (3, 7)])
    assert [actual_height(p, 5) for p in (3, 7)] == [2, 1]
    trees = word_trees("", 16, 4)
    counts = {}
    first = None
    for tree in trees:
        obstruction = covering_prime(tree)
        counts[obstruction] = counts.get(obstruction, 0) + 1
        if first is None and obstruction is None:
            first = tree
    assert len(trees) == 53946
    assert counts == {11: 17199, 17: 4408, None: 32339}
    leaves = "3333 3337 3391 3393 3931 3937 3973 3979 9313 9319 9391 9397 9931 9933 9973 9979".split()
    certificate = {leaf[:i] for leaf in leaves for i in range(5)}
    assert len(certificate) == 31 and set(first) == certificate
    primes = (2, 3, 5, 7, *TEST_PRIMES)
    roots = (1, 1, 1, 2, 10, 11, 13, 2, 1, 1, 2)
    for p, r in zip(primes, roots):
        assert all((10**len(w)*r + int(w or '0')) % p for w in certificate)
    print("Height-four embeddings by first obstruction:", counts)
    print("First admissible embedding, vertices in preorder:", first)


if __name__ == "__main__":
    main()
