"""Bound the union of support caps along a rooted tree using radius intervals."""
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
import argparse
import json

from shadow_cap_area import SCALE, ceil_div, cosine_upper, increment


def make_trees(n):
    levels = {1: [()]}
    for size in range(2, n+1):
        def build(remaining, start, children):
            if not remaining:
                yield tuple(sorted(children))
                return
            for i in range(start, remaining+1):
                for child in levels[i]:
                    yield from build(remaining-i, i, children+(child,))
        levels[size] = sorted(set(build(size-1, 1, ())))
    return levels[n]


def signature(tree):
    return '('+''.join(sorted(signature(c) for c in tree))+')'


def tree_bounds(trees, kappa, bins, angles):
    cap = Fraction(kappa)*SCALE
    assert cap.denominator == 1
    cap = int(cap)
    grid = [SCALE + (cap-SCALE)*i//bins for i in range(bins+1)]
    cosines = cosine_upper(angles)
    unit = 2*angles*SCALE
    # An edge from a child in interval i to a parent in interval j needs i<=j.
    edges = [[increment(grid[i], grid[i+1], grid[j+1], cosines)
              for i in range(j+1)] for j in range(bins)]
    @lru_cache(None)
    def child_gain(tree):
        descendants = [child_gain(c) for c in tree]
        totals = [sum(s[i] for s in descendants) for i in range(bins)]
        return [max(gain + totals[i] for i,gain in enumerate(row)) for row in edges]
    root = ceil_div((cap-SCALE)*unit, cap)
    return {signature(t): Fraction(root + sum(child_gain(c)[-1] for c in t), unit) for t in trees}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("kappa")
    parser.add_argument("--size", type=int, default=9)
    parser.add_argument("--bins", type=int, default=64)
    parser.add_argument("--angles", type=int, default=32)
    parser.add_argument("--polar", type=Path)
    args = parser.parse_args()
    trees = make_trees(args.size)
    if args.polar:
        excluded = set(json.loads(args.polar.read_bytes())['known_polar'])
        trees = [tree for tree in trees if signature(tree) not in excluded]
    bounds = tree_bounds(trees, args.kappa, args.bins, args.angles)
    passed = sum(bound < 2 for bound in bounds.values())
    worst = max(bounds,key=bounds.get)
    print(args.kappa, passed, 'of', len(bounds), 'excluded; maximum normalized area',
          bounds[worst], float(bounds[worst]), worst)
