"""Verify both parts of the exact eight-face exclusion and their joint coverage."""
import itertools
import json
from pathlib import Path
from verify import canonical_form
from verify_cut import check_tree
from depthcut import depth_bounds
from cap_polynomial import certify, direct, poly
from fractions import Fraction as F


def cap_check():
    for i,j in itertools.product(range(5),range(4)):
        b,r=F(i,4),F(j,3)
        ans=sum(c*b**k*r**l for k,row in enumerate(poly) for l,c in enumerate(row))
        if ans!=direct(b,r):
            raise ValueError("incorrect slab polynomial")
    box_count,minimum=certify((F(0),F(1),F(0),F(1)))
    if minimum<=0:raise ValueError("invalid Bernstein certificate")
    return box_count


def main():
    base=Path(__file__).resolve().parent
    boxes=cap_check()
    seen=set()
    tally=[0,0]
    parts=[('santalo8_hybrid.json',40,48),('s111_8_hybrid_2_3.json',100,111)]
    for filename,D,upper in parts:
        part=[0,0]
        data=json.loads((base/filename).read_text())
        for key,node in data.items():
            p=tuple(map(int,key.split(',')))
            if len(p)!=7:raise ValueError("wrong number of vertices")
            shape=canonical_form(p)
            if shape in seen:raise ValueError("tree repeated across certificate parts")
            seen.add(shape)
            check_tree(p,depth_bounds(p),(0,)*7,(upper,)*7,node,D,part)
        tally=[a+b for a,b in zip(tally,part)]
        print(f"{filename}: {len(data)} shapes, {part[0]} cells, {part[1]} matrix tests",flush=True)
    expected={canonical_form(p) for p in itertools.product(*(range(i) for i in range(1,8)))}
    if expected!=seen:raise ValueError("incomplete joint coverage")
    print(f"PASS: {len(seen)} rooted shapes, {tally[0]} certified cells, {tally[1]} matrix tests; "
          f"the sharper coefficient bound passed on {boxes} Bernstein rectangles.")


if __name__=='__main__':main()
