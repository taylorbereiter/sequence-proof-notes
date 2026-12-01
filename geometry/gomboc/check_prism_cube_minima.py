"""Independent edge-by-edge 3^8 enumeration for the final 620 nearest-point records."""
from itertools import product
from pathlib import Path
import json,sys

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions.")
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()))

from e17dual_assigned_joint import audit
from e17dual_assigned_projection import facet_arrows
from e17dual_edge_minima import patterns
from e17dual_replay import prec
from e17dual_shape_parent_rows import forbidden


def brute(fs,t,r,s):
    par,_=prec(fs,t,r);unused=facet_arrows(fs,t,s)
    blocked=set(forbidden(tuple(par[i] for i in range(10))))
    for v in range(10):
        a=par[v]
        while a is not None:blocked.add((a,v));a=par[a]
    blocked.update((r,w) for w in range(10) if w!=r)
    next_direction={}
    for (i,j),(f,g) in unused.items():
        for a,b in ((i,j),(j,i)):
            cycle=list(fs[f]);k=cycle.index(a);left=cycle[k-1];right=cycle[(k+1)%len(cycle)]
            next_direction[a,b]=(a,left if right==b else right)
    for pair in next_direction:
        seq=[];p=pair
        while p in next_direction and p not in seq and p not in blocked:
            seq.append(p);p=next_direction[p]
        if p in seq or p in blocked:blocked.update(seq)
    chosen={(i,j) for i,j in par.items() if j is not None};out=set()
    for picks in product(*[[-1,i,j] for i,j in unused]):
        up=chosen.copy();nearest=[None]*len(fs);ok=True
        for ((i,j),(f,g)),v in zip(unused.items(),picks):
            nearest[f]=v
            if v!=-1:up.add((v,j if v==i else i))
        if up&blocked or any((b,a) in up for a,b in up):continue
        for (i,j),(f,g) in unused.items():
            a=nearest[f]
            if a==-1:continue
            b=j if a==i else i
            if next_direction[a,b] not in up or any((a,v) in blocked for v in fs[f]):ok=False;break
        if not ok:continue
        for v in range(10):
            # Count link sign changes by traversing each facet's corner pair once.
            changes=0
            for face in fs:
                if v not in face:continue
                j=face.index(v);a=face[j-1];b=face[(j+1)%len(face)]
                changes+=((v,a) in up)!=((v,b) in up)
            if changes>2:ok=False;break
        if ok:out.add(tuple(nearest))
    return out


def run(base):
    cases={}
    for file in (base/'certificates').glob('*.json'):
        obj=json.loads(file.read_bytes())
        if (obj.get('tree'),obj.get('root'),obj.get('mode'))!=(85596,3,'canonical-physical-cover'):continue
        for branch in obj['branches']:
            if branch.get('polar') in (1,5) and branch.get('minima_mode'):cases[branch['polar']]=branch
    assert set(cases)=={1,5}
    for stable,rec in sorted(cases.items()):
        fs=tuple(map(tuple,rec['faces']))
        assert rec['root']==3 and rec['tree']==85596 and rec['polar']==stable
        independent=brute(fs,85596,3,stable)
        assert independent==set(patterns(fs,85596,3,stable))
        forced=sorted(i for i in range(9) if {q[i] for q in independent}=={-1})
        fan_sets=[set(tuple(sorted(z)) for z in f) for f in [rec['fan'],*rec['additional_fans']]]
        print(stable,'independent patterns',len(independent),'forced interior',forced,
              'fan sizes',[len(f) for f in fan_sets],'reused tetrahedra',len(set.intersection(*fan_sets)),
              'integer matrices/residual',audit(rec))


if __name__=='__main__':run(Path(sys.argv[1]).resolve())
