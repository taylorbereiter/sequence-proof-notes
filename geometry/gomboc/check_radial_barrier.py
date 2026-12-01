"""Enclose a two-peak radial barrier by exact comparison on the true edge graph."""
from argparse import ArgumentParser
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

from all_pairs_verify import centroid, dot, ridges


def segment_floor(a, b):
    delta = [y-x for x, y in zip(a, b)]
    length = dot(delta, delta)
    if not length:
        return F(dot(a, a))
    projection = -dot(a, delta)
    if projection <= 0:
        return F(dot(a, a))
    if projection >= length:
        return F(dot(b, b))
    return F(dot(a, a)) - F(projection**2, length)


def biggest_pair(points, edges):
    squared = [dot(p, p) for p in points]
    links = sorted(((segment_floor(points[i], points[j]), i, j) for i, j in edges), reverse=True)
    parent = list(range(len(squared)))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    best = F(1)
    result = None
    for level, i, j in links:
        a, b = root(i), root(j)
        if a == b:
            continue
        if squared[a] < squared[b]:
            a, b = b, a
        parent[b] = a
        if level <= 0:
            raise ValueError('Body must contain the reference point strictly')
        candidate = squared[b]/level
        if candidate > best:
            best = candidate
            result = (b, a, squared[b], level)
    if len({root(i) for i in range(len(points))}) != 1:
        raise ValueError('Disconnected edge graph')
    return result


def grid_root(value):
    return isqrt(value.numerator // value.denominator)


def check(path, side, bits=88):
    rows = json.loads(path.read_bytes())['planes']
    vertices, ridges_to_faces, cycles = ridges(rows)
    center = centroid(cycles)
    if side == 'faces':
        points = [[v/(r[3]-dot(r, center)) for v in r[:3]] for r in rows]
        edges = list(ridges_to_faces.values())
    else:
        points = [[F(v[k], v[3])-center[k] for k in range(3)] for v in vertices]
        indices = {v: i for i, v in enumerate(vertices)}
        edges = [(indices[a], indices[b]) for a, b in ridges_to_faces]
    scale = 1 << bits
    grid = [[x*scale//1 for x in p] for p in points]
    pair = biggest_pair(grid, edges)
    if pair is None:
        return None
    i, j, peak, saddle = pair
    # Every interpolated point on an original edge is within sqrt(3)<2 grid
    # units of its proxy. Both segment minima and maximin path heights inherit this error.
    p, s = grid_root(peak), grid_root(saddle)
    if s <= 2:
        raise ValueError('Insufficient precision')
    scale_out = 10**6
    lo = (p-2)*scale_out//(s+3)
    hi = 1+(p+3)*scale_out//(s-2)
    return {'side':side, 'marked_indices':[i,j], 'ratio_millionths':[lo,hi],
            'minimum_symmetric_radial_change_ppm': max(0,(lo-scale_out)*scale_out//(lo+scale_out))}


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('side', choices=['faces','vertices'])
    parser.add_argument('files', type=Path, nargs='+')
    args = parser.parse_args()
    for f in args.files:
        print(f.name, json.dumps(check(f,args.side)), flush=True)
