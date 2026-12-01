"""Recompute simultaneous corner and face choices from the two published tree lists.

Run with standard Python and assertions enabled. The two arguments are the
unchanged proof ZIPs linked in ordered-shadow-choices.md, in face, corner order.
"""

import argparse
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, product
import json
from math import factorial
from pathlib import Path
from zipfile import ZipFile


def rooted_shape(parents):
    children = [[] for _ in range(len(parents) + 1)]
    for child in range(len(parents), 0, -1):
        word = '(' + ''.join(sorted(children[child])) + ')'
        children[parents[child - 1]].append(word)
    return '(' + ''.join(sorted(children[0])) + ')'


def allowed_parent_sets(shapes):
    """Enumerate products of parent sets, verifying every tree in the product."""
    n = len(next(iter(shapes))) // 2
    trees = {p for p in product(*(range(i) for i in range(1, n)))
             if rooted_shape(p) in shapes}
    place = [factorial(i) for i in range(n - 1)]
    def encode(p):
        return sum(a * w for a, w in zip(p, place))
    allowed = {encode(p) for p in trees}
    assert len(allowed) == len(trees)
    for anchor in sorted(trees):
        origin = encode(anchor)
        extras = [(i, j, (j - base) * place[i]) for i, base in enumerate(anchor)
                  for j in range(base + 1, i + 1)
                  if origin + (j - base) * place[i] in allowed]
        groups = [[p] for p in anchor]
        def extend(start, codes):
            yield tuple(tuple(g) for g in groups)
            for k in range(start, len(extras)):
                i, j, delta = extras[k]
                added = [q + delta for q in codes
                         if (q // place[i]) % (i + 1) == anchor[i]]
                if all(q in allowed for q in added):
                    groups[i].append(j)
                    yield from extend(k + 1, codes + added)
                    groups[i].pop()
        yield from extend(0, [origin])


def connected(rows, vertices):
    if not vertices:
        return False
    todo = vertices & -vertices
    seen = 0
    while todo:
        bit = todo & -todo
        seen |= bit
        todo = (todo ^ bit) | (rows[bit.bit_length()-1] & vertices & ~seen)
    return seen == vertices


def completions(groups):
    """Add physical edges to reach seventeen, enforcing the necessary degrees."""
    outdegree = [0] + list(map(len, groups))
    missing_count = 17 - sum(outdegree)
    if missing_count < 0:
        return
    rows = [0] * 10
    for i, parents in enumerate(groups, 1):
        for j in parents:
            rows[i] |= 1 << j
            rows[j] |= 1 << i
    degrees = [r.bit_count() for r in rows]
    lower = [max(3, d, out + 1) for d, out in zip(degrees, outdegree)]
    if max(lower) > 6 or sum(lower) > 34:
        return
    other = [(a, b) for a, b in combinations(range(10), 2)
             if not (rows[a] >> b) & 1 and max(degrees[a], degrees[b]) < 6]
    for new_edges in combinations(other, missing_count):
        graph = rows.copy()
        for a, b in new_edges:
            graph[a] |= 1 << b
            graph[b] |= 1 << a
        if any(not lo <= r.bit_count() <= 6 for r, lo in zip(graph, lower)):
            continue
        if all(connected(graph, 1023 ^ (1 << a) ^ (1 << b))
               for a, b in combinations(range(10), 2)):
            yield tuple(graph)


@cache
def possible_faces(graph):
    """Any polyhedral completion has exactly these induced nonseparating cycles."""
    faces = []
    for size in range(3, 7):
        for subset in combinations(range(10), size):
            mask = sum(1 << v for v in subset)
            if not all((graph[v] & mask).bit_count() == 2 for v in subset):
                continue
            if not connected(graph, mask) or not connected(graph, 1023 ^ mask):
                continue
            cycle = [subset[0]]
            used = 1 << subset[0]
            while len(cycle) < size:
                fresh = graph[cycle[-1]] & mask & ~used
                bit = fresh & -fresh
                assert bit
                cycle.append(bit.bit_length() - 1)
                used |= bit
            assert graph[cycle[-1]] & (1 << cycle[0])
            faces.append(tuple(cycle))
    incidence = Counter(tuple(sorted((a,b))) for f in faces for a,b in zip(f, f[1:]+f[:1]))
    if len(faces) == 9 and len(incidence) == 17 and set(incidence.values()) == {2}:
        return faces
    return []


def verdict(groups, graph, allowed):
    faces = possible_faces(graph)
    if not faces:
        return 'boundary'
    base = [set()] + [set(p) for p in groups]
    required = [p.copy() for p in base]
    for face in faces:
        for k, v in enumerate(face):
            if face[k-1] in base[v] and face[(k+1) % len(face)] in base[v]:
                if v != max(face):
                    return 'radius'
                required[v].update(w for w in face if w != v)
    if any(rooted_shape(p) not in allowed for p in product(*required[1:])):
        return 'tree'
    return 'survives'


def read_shapes(path, filename, digest):
    assert sha256(path.read_bytes()).hexdigest() == digest
    with ZipFile(path) as archive:
        return set(json.loads(archive.read(filename)))


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('polar_archive', type=Path)
    parser.add_argument('primal_archive', type=Path)
    args = parser.parse_args()
    polar = read_shapes(args.polar_archive, 'six-survivors.json', POLAR_SHA)
    primal = read_shapes(args.primal_archive, 'forty-six-survivors.json', PRIMAL_SHA)
    polar_counts = Counter(sum(map(len, g)) for g in allowed_parent_sets(polar))
    assert polar_counts == {8:70, 9:105, 10:52, 11:9}
    print('Polar radius-ordered sets by number of arrows:', dict(sorted(polar_counts.items())))
    counts, stages = Counter(), Counter()
    for g in allowed_parent_sets(primal):
        arrows = sum(map(len, g))
        counts[arrows] += 1
        if arrows >= 15:
            for graph in completions(g):
                stages[arrows, verdict(g, graph, primal)] += 1
    assert counts[9] == 2160 and sum(counts.values()) == 148025
    assert stages == {(15,'boundary'):1705, (15,'radius'):156, (15,'tree'):1094}
    print('Primal ordered sets:', sum(counts.values()), 'including', counts[9], 'trees.')
    for (arrows, reason), count in sorted(stages.items()):
        print(arrows, reason, count)
    print('Every 17-edge candidate has at most 14 actual edges with a weak uphill derivative.')


PRIMAL_SHA = '3fc56299270fae99f36ef500ddb66148d2b31abd1cbf92c1fb5e3777adad75a4'
POLAR_SHA = '611801d9fe787610197dbc13dbefd5da206cda323bf22bcfd3a672aa4aa9c8c1'

if __name__ == '__main__':
    main()
