"""Replay strict geometry tests on all labeled assignments, without the earlier affine filters."""

import gzip
import json
import runpy
import sys
from collections import Counter
from functools import cache
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_benchmark_opposite_rays import archive, edges, metric_rows, passes, positive_dependence, witnesses


def main(directory):
    with archive(directory, 'joint-benchmark-affine-contacts.zip',
                 '812079471db918971e6752a7dfe6ee34d30241dedf04b77a09854d0c0a2fb602') as z, TemporaryDirectory() as temp:
        atlas = z.read('gomboc-chain-chart-atlas.zip')
        rows = json.loads(z.read('three-mass-tests-half.json'))
        for name in ('three-mass-tests-direct.py', 'contact_metric.py'):
            z.extract(name,temp)
        image = runpy.run_path(str(Path(temp)/'three-mass-tests-direct.py'))['image']
        geometry = runpy.run_path(str(Path(temp)/'contact_metric.py'))
    with ZipFile(BytesIO(atlas)) as z:
        coordinates = json.loads(z.read('points.json'))
    with archive(directory, 'gomboc-peak-path-joint-census.zip',
                 '38b395e1e8ce4debdb980631169dc1de5beca8ea58cf8ce399330bca1041d108') as z:
        face_atlas = json.loads(z.read('atlas.json'))
        census = json.loads(gzip.decompress(z.read('remaining.json.gz')))
    with archive(directory, 'gomboc-quarter-volume-benchmarks.zip',
                 '21617c39434f109415631b707fb3d9175783941fe4b120cd455fe91a0f71f431') as z, TemporaryDirectory() as temp:
        for name in ('replay.py','benchmark_flags.py'):
            z.extract(name,temp)
        sys.path.insert(0,temp)
        reference = runpy.run_path(str(Path(temp)/'replay.py'))
        __import__('benchmark_flags')
        sys.path.remove(temp)
    records = json.loads(Path(__file__).with_name('benchmark-open-metric-relations.json').read_bytes())
    relations = {(int(m),t,r,s):proof for m,rows_here in records.items() for t,r,s,proof in rows_here}
    used = set()
    counts = Counter()
    for m,face,power,*_ in rows:
        if str(m) not in census:
            counts['layouts previously excluded'] += 1
            continue
        counts['layouts tested'] += 1
        faces = face_atlas[m]
        p = image(coordinates[str(m)], None if face is None else faces[face], power)
        x,q = geometry['centered_data'](p,faces)
        slack = [[geometry['dot'](v,w) for v in x] for w in q]
        heights = ([-min(col) for col in zip(*slack)], [-min(row) for row in slack])
        # Three other vertices means all four barycentric weights are strictly positive.
        ray_sets = tuple([{labels:k for labels,k in table.items() if len(labels)==3}
                          for table in witnesses(coords)] for coords in (x,q))
        edge_faces = {}
        for i, polygon in enumerate(faces):
            for edge in edges(polygon):
                edge_faces.setdefault(edge,[]).append(i)

        @cache
        def graph(tree, side):
            result = [[] for _ in (x,q)[side]]
            for j,(corners,walls) in enumerate(edge_faces.items()):
                if (tree >> j & 1) != side:
                    a,b = (corners,walls)[side]
                    result[a].append(b)
                    result[b].append(a)
            return result

        @cache
        def passes_open_tests(tree,side,root):
            return passes(graph(tree,side), root, ray_sets[side], heights[side], short=True)

        marks = set()
        for bits,vertices,walls in reference['actions'](faces,list(edge_faces)):
            for tree,root,mask in census[str(m)]:
                t = reference['relabel'](tree,bits)
                marks.update((t,vertices[root],walls[s]) for s in range(9) if mask >> s & 1)
        counts['labeled assignments'] += len(marks)
        for t,r,s in marks:
            if not (passes_open_tests(t,0,r) and passes_open_tests(t,1,s)):
                counts['excluded by open ray tests'] += 1
                continue
            key = m,t,r,s
            side, selected = relations[key]
            co = metric_rows((x,q)[side],graph(t,side),(r,s)[side])
            positive_dependence(co, list(map(tuple,selected)))
            counts['excluded by open metric tests'] += 1
            used.add(key)
    assert set(relations) == used
    assert counts == {'layouts previously excluded':30,'layouts tested':519,'labeled assignments':78349,
                      'excluded by open ray tests':78340,'excluded by open metric tests':9}
    print(json.dumps(counts,indent=2))


if __name__ == '__main__':
    assert __debug__
    main(Path(sys.argv[1]))
