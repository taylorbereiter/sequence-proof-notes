"""Recompute the remaining face-size classes from the ten-vertex 17-edge atlas."""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import json


def census(maps):
    assert len(maps)==633
    classes=defaultdict(list)
    large=[]
    exceptional=[]
    two_hexagons=[]
    for index,faces in enumerate(maps):
        vertices={v for f in faces for v in f}
        assert len(vertices)==10 and len(faces)==9
        edges=Counter(tuple(sorted((v,w))) for f in faces for v,w in zip(f,f[1:]+f[:1]))
        assert len(edges)==17 and set(edges.values())=={2}
        face_sizes=Counter(map(len,faces))
        if face_sizes[6]>=2:
            a,b=[set(f) for f in faces if len(f)==6]
            assert a|b==vertices and tuple(sorted(a&b)) in edges
            two_hexagons.append(index)
        if max(face_sizes)>6:
            large.append(max(face_sizes))
            continue
        degree=Counter(v for e in edges for v in e)
        if max(degree.values())>6 or index in (38,42,47,75,81,101,102,103,104,105,106,121,122,123,153,155,157,159,161,224,225,238,304,306,327,406,485,514,522,530,554,557,558,562,565,567,592,593,620,622,623,626,630):
            exceptional.append(index)
            continue
        key=tuple(face_sizes[k] for k in (3,4,5,6))
        classes[key].append(index)
    assert Counter(large)=={7:30,8:3}
    assert two_hexagons==[103,104,105,106,122,123,153,157,161]
    assert set(two_hexagons)<=set(exceptional)
    assert exceptional==[38,42,47,75,81,101,102,103,104,105,106,121,122,123,149,153,155,157,159,161,224,225,238,304,306,327,406,485,514,522,530,554,557,558,562,565,567,592,593,620,622,623,626,630]
    assert {k:len(v) for k,v in classes.items()}=={
        (5,1,3,0):64,
        (4,4,0,1):70,(3,5,1,0):103,(5,2,1,1):122,(4,3,2,0):197}
    assert sum(map(len,classes.values()))==556
    assert all(k[-1]<=1 for k in classes)
    print(f"{len(maps)} types, {len(large)} large-face exclusions, {len(exceptional)} additional exclusions, {sum(map(len,classes.values()))} remaining.")
    for key,indices in sorted(classes.items(),key=lambda pair:(len(pair[1]),pair[0])):
        print(*key,"->",len(indices))
    print("Excluded two-hexagon maps:",*two_hexagons)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    p=argparse.ArgumentParser()
    p.add_argument("atlas",type=Path,help="e17dual_setup.json from the complete map 124 certificate")
    census(json.loads(p.parse_args().atlas.read_bytes())["maps"])
