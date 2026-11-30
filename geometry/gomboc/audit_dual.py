"""Independent audit of capped polar weight certificates using exact segment clipping."""
from fractions import Fraction as F
from itertools import combinations,product
from math import lcm
from pathlib import Path
import json
import sys
from replay_alternate import shape,labeled_tree,adjacency,extreme_points,check_leaf


def depth_constants(parents):
    vals=[F(0),F(0),F(1,8),F(1,4),F(2776,8000),F(27,64),
          F(3856,8000),F(4248,8000),F(4576,8000)]
    levels=[0]
    for i,p in enumerate(parents,1):
        assert 0<=p<i
        d=1+levels[p]
        if d not in (1,2,3,5):
            x=F(333,106*(d+1))
            assert (1-x**2/2+x**4/24)**(d+1)<vals[d]
        levels.append(d)
    return [vals[d] for d in levels[1:]]


def clipped_vertices(box,coeff):
    # The uncut box slice has edges parallel to e_i-e_j. Intersect all its
    # segments in those directions with the added plane; in particular this
    # includes every new vertex of the clipped polytope.
    vs=set(extreme_points(box))
    pairs=[(v,sum(a*w for a,w in zip(v,coeff))-1) for v in vs]
    result={v for v,value in pairs if value>=0}
    for (v,a),(w,b) in combinations(pairs,2):
        if a*b>=0 or sum(x!=y for x,y in zip(v,w))!=2:continue
        result.add(tuple((a*y-b*x)/(a-b) for x,y in zip(v,w)))
    return result


def audit(file,n,unit):
    if not __debug__:raise ValueError('Enable Python assertions')
    wanted={shape(labeled_tree(code,n)) for code in product(range(n),repeat=n-2)}
    seen=set();cells=tests=0
    for key,node in json.loads(Path(file).read_text()).items():
        par=tuple(map(int,key.split(',')));assert len(par)==n-1
        coeff=depth_constants(par)
        rooted=shape(adjacency([(i,p) for i,p in enumerate(par,1)],n))
        assert rooted not in seen;seen.add(rooted)
        active=[(node,[(F(0),F(6,5))]*(n-1))]
        while active:
            cell,box=active.pop()
            if len(cell)==4 and isinstance(cell[0],int):
                i,step,left,right=cell
                lo,hi=box[i];cut=F(step,unit)
                assert lo<cut<hi
                active.extend(((left,box[:i]+[(lo,cut)]+box[i+1:]),(right,box[:i]+[(cut,hi)]+box[i+1:])))
                continue
            pts=clipped_vertices(box,coeff)
            if not cell:assert not pts;continue
            cells+=1
            if len(cell)==1:
                options=[(cell[0],None,None)]
            else:
                tag,h,d,ms=cell;assert tag=='dual' and 0<h<n
                assert len(d)==n-1 and all(type(x)==int for x in d)
                pool=[j for j in range(n) if j!=h]
                atoms=[(h,)*5+(i,)*6+(j,)*6+(s,)*3 for s in pool
                       for i,j in combinations([v for v in pool if v!=s],2)]
                assert len(ms)==len(atoms)
                options=[(m,t,d) for m,t in zip(ms,atoms)]
            for w in pts:
                den=lcm(*(x.denominator for x in w))
                for m,t,d in options:
                    check_leaf(par,m,w,den,t,d);tests+=1
    assert seen==wanted
    print('PASS:',len(seen),'rooted shapes;',cells,'cells;',tests,'exact tests')


if __name__=='__main__':audit(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
