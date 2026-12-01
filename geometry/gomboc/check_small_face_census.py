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
    for index,faces in enumerate(maps):
        vertices={v for f in faces for v in f}
        assert len(vertices)==10 and len(faces)==9
        edges=Counter(tuple(sorted((v,w))) for f in faces for v,w in zip(f,f[1:]+f[:1]))
        assert len(edges)==17 and set(edges.values())=={2}
        face_sizes=Counter(map(len,faces))
        if max(face_sizes)>6:
            large.append(max(face_sizes))
            continue
        degree=Counter(v for e in edges for v in e)
        if max(degree.values())>6 or index in (101,104,105,106,153,306,554):
            exceptional.append(index)
            continue
        key=tuple(face_sizes[k] for k in (3,4,5,6))
        classes[key].append(index)
        if key[-1]==2:
            a,b=[set(f) for f in faces if len(f)==6]
            assert a|b==vertices and tuple(sorted(a&b)) in edges
    assert Counter(large)=={7:30,8:3}
    assert exceptional==[101,104,105,106,149,153,306,554]
    assert {k:len(v) for k,v in classes.items()}=={
        (6,1,0,2):5,(6,0,2,1):13,(2,7,0,0):14,(5,1,3,0):64,
        (4,4,0,1):72,(3,5,1,0):103,(5,2,1,1):123,(4,3,2,0):198}
    assert sum(map(len,classes.values()))==592
    assert classes[6,1,0,2]==[103,122,123,157,161]
    print("633 types, 33 large-face exclusions, 8 additional exclusions, 592 remaining.")
    for key,indices in sorted(classes.items(),key=lambda pair:(len(pair[1]),pair[0])):
        print(*key,"->",len(indices))
    print("Two-hexagon maps:",*classes[6,1,0,2])


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    p=argparse.ArgumentParser()
    p.add_argument("atlas",type=Path,help="e17dual_setup.json from the complete map 124 certificate")
    census(json.loads(p.parse_args().atlas.read_bytes())["maps"])
