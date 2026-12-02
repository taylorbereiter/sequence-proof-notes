"""Test exact barycentric witnesses on both rooted trees of a fixed affine class."""

import gzip
import json
import runpy
import sys
from collections import Counter
from fractions import Fraction as Q
from io import BytesIO
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_double_width import extent
from check_retained_face_fans import archive, edges


def witnesses(points):
    """At each possible root record the largest k for each minimal positive support."""
    def determinant(a, b, c):
        return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
                + a[2]*(b[0]*c[1]-b[1]*c[0]))
    triples = {t: determinant(*(points[i] for i in t)) for t in combinations(range(len(points)), 3)}
    result = [dict() for _ in points]
    for labels in combinations(range(len(points)), 4):
        coeff = [(-1)**j * triples[labels[:j]+labels[j+1:]] for j in range(4)]
        if min(coeff) < 0 < max(coeff) or not any(coeff):
            continue
        coeff = list(map(abs, coeff))
        total = sum(coeff)
        for r, value in zip(labels, coeff):
            if not 0 < value < total:
                continue
            support = tuple(i for i, w in zip(labels, coeff) if w and i != r)
            k = Q(value, total-value)
            assert all((total-value)*k*points[r][j] + sum(w*points[i][j] for i, w in zip(labels, coeff) if i != r) == 0 for j in range(3))
            result[r][support] = max(result[r].get(support, 0), k)
    return result


def tree_paths(graph, r):
    order = [r]
    parent = {r: None}
    for v in order:
        for w in graph[v]:
            if w not in parent:
                parent[w] = v
                order.append(w)
    assert len(parent) == len(graph)
    paths = {v: {} for v in order}
    for v in order:
        child = v
        distance = 0
        while parent[child] is not None:
            distance += 1
            ancestor = parent[child]
            paths[ancestor][v] = (child, distance)
            child = ancestor
    return paths


def metric_rows(points, graph, root):
    def form(a, b):
        return tuple(a[i]*b[j] + (a[j]*b[i] if i != j else 0)
                     for i in range(3) for j in range(i, 3))
    def difference(a, b):
        return tuple(x-y for x, y in zip(a,b))
    result = {}
    for v, row in tree_paths(graph, root).items():
        for w, (_, depth) in row.items():
            if depth == 1:
                result['edge', w, v] = form(points[w], difference(points[v], points[w]))
    for i, p in enumerate(points):
        if i != root:
            result['radius', i] = difference(form(points[root], points[root]), form(p,p))
        result['positive', i] = form(p,p)
    for i, j in combinations(range(len(points)), 2):
        d = difference(points[i], points[j])
        result['distance', i, j] = form(d, d)
    return result


def positive_dependence(rows, selected):
    """Check an exact positive relation between seven quadratic-form coefficients."""
    vectors = [rows[key] for key in selected]
    augmented = [list(col[:6])+[-col[6]] for col in zip(*vectors)]
    for j in range(6):
        p = next(i for i in range(j,6) if augmented[i][j])
        augmented[p], augmented[j] = augmented[j], augmented[p]
        augmented[j] = [v/augmented[j][j] for v in augmented[j]]
        for i in range(6):
            if i != j:
                c = augmented[i][j]
                augmented[i] = [a-c*b for a,b in zip(augmented[i],augmented[j])]
    weights = [row[-1] for row in augmented]+[Q(1)]
    assert min(weights) > 0
    assert all(sum(v*w for v,w in zip(col,weights)) == 0 for col in zip(*vectors))
    assert any(key[0] == 'distance' for key in selected)


def passes(graph, root, rays, endpoints, short=False):
    paths = tree_paths(graph, root)
    def beyond(k, group):
        m, n = sorted([*group.values(), 0, 0], reverse=True)[:2]
        if m == 1 or (m == 2 and not n):
            return True
        return 8*k > 1 if m == 2 else extent(m, n)*k > 1
    all_branches = {}
    for child, d in paths[root].values():
        all_branches[child] = max(all_branches.get(child, 0), d)
    width_ok = not beyond(1/endpoints[root], all_branches)
    if short and not width_ok:
        return False
    result = [width_ok, True, True]
    for r, descendants in paths.items():
        for labels, k in rays[r].items():
            if not all(i in descendants for i in labels):
                continue
            group = {}
            for i in labels:
                branch, d = descendants[i]
                group[branch] = max(group.get(branch, 0), d)
            if beyond(k, group):
                if short:
                    return False
                result[2] = False
                if r == root:
                    result[1] = False
    assert result[0] or not result[1]
    return True if short else result


def main(directory):
    with archive(directory, 'joint-benchmark-affine-contacts.zip',
                 '812079471db918971e6752a7dfe6ee34d30241dedf04b77a09854d0c0a2fb602') as z, TemporaryDirectory() as temp:
        contacts = {m: set(map(tuple, c)) for m, _, _, c in json.loads(z.read('joint-benchmark-complement-survivors.json'))}
        atlas = z.read('gomboc-chain-chart-atlas.zip')
        rows = json.loads(z.read('three-mass-tests-half.json'))
        z.extract('three-mass-tests-direct.py', temp)
        z.extract('contact_metric.py', temp)
        image = runpy.run_path(str(Path(temp)/'three-mass-tests-direct.py'))['image']
        geometry = runpy.run_path(str(Path(temp)/'contact_metric.py'))
    with ZipFile(BytesIO(atlas)) as z:
        raw = json.loads(z.read('points.json'))
    with archive(directory, 'gomboc-peak-path-joint-census.zip',
                 '38b395e1e8ce4debdb980631169dc1de5beca8ea58cf8ce399330bca1041d108') as z:
        atlas_faces = json.loads(z.read('atlas.json'))
        census = json.loads(gzip.decompress(z.read('remaining.json.gz')))
    with archive(directory, 'gomboc-quarter-volume-benchmarks.zip',
                 '21617c39434f109415631b707fb3d9175783941fe4b120cd455fe91a0f71f431') as z, TemporaryDirectory() as temp:
        ratios = json.loads(gzip.decompress(z.read('ratios.json.gz')))
        for name in ('benchmark_flags.py', 'replay.py'):
            z.extract(name, temp)
        sys.path.insert(0, temp)
        previous = runpy.run_path(str(Path(temp)/'replay.py'))
        __import__('benchmark_flags')
        sys.path.remove(temp)
    counts = Counter()
    layouts = Counter()
    survivors = {}
    for m, face, power, *_ in rows:
        if not contacts[m] or str(m) not in census:
            continue
        faces = atlas_faces[m]
        edge_faces = {}
        for f, face_labels in enumerate(faces):
            for edge in edges(face_labels):
                edge_faces.setdefault(edge, []).append(f)
        ed = list(edge_faces)
        candidates = set()
        for bits, vertices, walls in previous['actions'](faces, ed):
            for tree, root, mask in census[str(m)]:
                for rest in range(9):
                    if mask >> rest & 1 and (vertices[root], walls[rest]) in contacts[m]:
                        candidates.add((previous['relabel'](tree, bits), vertices[root], walls[rest]))
        marked = []
        for t, r, s in sorted(candidates):
            keep = previous['retained'](t, r, ed)
            if keep is None or Q(ratios[str(m)][','.join(map(str, keep))]) < Q(3,4):
                marked.append((t,r,s))
        if not marked:
            continue
        p = image(raw[str(m)], None if face is None else faces[face], power)
        x, q = geometry['centered_data'](p, faces)
        slack = [[geometry['dot'](v, w) for v in x] for w in q]
        extremal = ([-min(col) for col in zip(*slack)], [-min(row) for row in slack])
        ray_sets = (witnesses(x), witnesses(q))
        for ray_set, heights in zip(ray_sets, extremal):
            assert all(max(table.values())*height == 1 for table, height in zip(ray_set, heights))
        local = Counter()
        for t, r, s in marked:
            graphs = ([[] for _ in x], [[] for _ in q])
            for j,(e, fg) in enumerate(edge_faces.items()):
                side = 0 if t >> j & 1 else 1
                a,b = e if side == 0 else fg
                graphs[side][a].append(b)
                graphs[side][b].append(a)
            results = [passes(g, root, ray, h) for g, root, ray, h in zip(graphs, (r,s), ray_sets, extremal)]
            local['input'] += 1
            for stage, a, b in zip(('opposite endpoint', 'root triangles', 'all descendant triangles'), *results):
                if a and b:
                    local[stage] += 1
            if all(res[-1] for res in results):
                survivors.setdefault(m, []).append((t,r,s))
                assert (m,t,r,s) == (17,92850,4,5)
                positive_dependence(metric_rows(x,graphs[0],r), [
                    ('edge',6,7), ('edge',5,6), ('edge',2,5), ('radius',8),
                    ('distance',1,9), ('distance',3,5), ('distance',5,8)])
                positive_dependence(metric_rows(q,graphs[1],s), [
                    ('edge',0,3), ('edge',1,0), ('edge',4,1), ('edge',7,4),
                    ('distance',0,1), ('distance',0,5), ('distance',4,7)])
        counts.update(local)
        layouts.update(local.keys())
    assert counts['input'] == 266 and layouts['input'] == 90
    assert [counts[k] for k in ('opposite endpoint','root triangles','all descendant triangles')] == [109,3,1]
    assert [layouts[k] for k in ('opposite endpoint','root triangles','all descendant triangles')] == [44,2,1]
    assert survivors == {17:[(92850,4,5)]}
    print('Labeled assignments:', dict(counts))
    print('Affine classes:', dict(layouts))
    print('Two positive metric identities exclude the final assignment:', survivors)


if __name__ == '__main__':
    assert __debug__
    main(Path(sys.argv[1]))
