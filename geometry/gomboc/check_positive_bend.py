"""Exact cross-check of the positive polar bend's edge-count law on four boundary cases and real data."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from functools import reduce
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
from all_pairs_verify import ridges

def plane(n):
    ds=lcm(*(F(v).denominator for v in n));a=[int(F(v)*ds) for v in n]+[ds];g=reduce(gcd,a)
    return tuple(v//g for v in a)

def check(rows,n,h,length):
    verts,edges,faces=ridges(rows)
    def level(v): return sum(F(v[j],v[3])*n[j] for j in range(3))-h
    height={v:level(v) for v in verts}
    assert min(height.values())<0<max(height.values()) and length>0 and 1-length*h>0
    extra_v=sum(height[a]*height[b]<0 for a,b in edges)
    extra_f=sum(min(height[v] for v in f)<0<max(height[v] for v in f) for f in faces)
    true=[]
    for row,f in zip(rows,faces):
        if min(height[v] for v in f)<0:true.append(tuple(row))
        if max(height[v] for v in f)>0:
            true.append(plane([(1-length*h)*F(row[j],row[3])+length*n[j] for j in range(3)]))
    vs,es,fs=ridges(true)
    assert len(vs)==len(verts)+extra_v and len(fs)==len(faces)+extra_f
    assert len(es)==len(edges)+extra_v+extra_f
    return len(edges),extra_v,extra_f,len(es)

if __name__=='__main__':
    cube=[tuple(s*int(i==j) for i in range(3))+(1,) for j in range(3) for s in (-1,1)]
    octa=[t+(1,) for t in product((-1,1),repeat=3)]
    for name,rows,n,h,expected in [('generic within cube',cube,(1,1,1),0,(12,6,6,24)),
           ('three existing vertices',cube,(1,1,1),1,(12,0,3,15)),('two existing edges',cube,(1,1,0),0,(12,0,2,14)),
           ('entire edge cycle',octa,(0,0,1),0,(12,0,0,12))]:
        got=check(rows,n,F(h),F(1,4));assert got==expected;print(name,got,flush=True)
    body=HERE/'E278.json'
    got=check(json.loads(body.read_bytes())['planes'],(1,2,3),F(0),F(1,5))
    assert got == (278, 42, 42, 362)
    print('actual 278-edge parent',got,flush=True)
