"""Exact explicit projective witnesses and the disjoint-facet census."""
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
from zipfile import ZipFile
import argparse,json

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
def det(a,b,c):return dot(a,cross(b,c))
def edges(faces):return {tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1])}
def centroid(p,faces):
    vol=0;mom=[0,0,0]
    for f in faces:
        if 0 in f:continue
        for i in range(1,len(f)-1):
            verts=[p[j] for j in (0,f[0],f[i],f[i+1])]
            m=abs(det(*(sub(x,p[0]) for x in verts[1:])));assert m
            vol+=m
            for k in range(3):mom[k]+=m*sum(x[k] for x in verts)
    return tuple(Q(v,4*vol) for v in mom)

def convex(p,fs):
    hull=set()
    for a,b,c in combinations(range(len(p)),3):
        n=cross(sub(p[b],p[a]),sub(p[c],p[a]))
        if not any(n):continue
        h=[dot(n,sub(v,p[a])) for v in p]
        if min(h)==0 or max(h)==0:hull.add(frozenset(j for j,v in enumerate(h) if not v))
    assert hull==set(map(frozenset,fs))
    actual={tuple(sorted(f&g)) for f,g in combinations(hull,2) if len(f&g)==2}
    assert actual==edges(fs)

def height(p,f):
    a,b,c=(p[i] for i in f[:3]);n=cross(sub(b,a),sub(c,a));values=[dot(n,sub(x,a)) for x in p]
    if min(values)<0:values=[-v for v in values]
    assert {i for i,v in enumerate(values) if not v}==set(f) and min(values)==0
    return [Q(v,max(values)) for v in values]

def make(p,faces,A,B):
    F=min((f for f in faces if not {A,B}.intersection(f)),key=lambda f:(len(f),f))
    u=height(p,F)
    sides=[height(p,f) for f in faces if {A,B}<=set(f)];assert len(sides)==2
    v=[i+j for i,j in zip(*sides)]
    basis=[[Q(1)]*len(p)]+[[q[k] for q in p] for k in range(3)]
    for l1,l2 in combinations(basis,2):
        t=Q(1,16)
        for _ in range(8):
            den=[a+t*b for a,b in zip(u,v)];assert min(den)>0
            y=[(t*a/d,t*b/d,h/d) for a,b,h,d in zip(l1,l2,u,den)]
            if not any(det(*(sub(y[j],y[a]) for j in (b,c,d))) for a,b,c,d in combinations(range(len(y)),4)):break
            g=centroid(y,faces)
            if g[2]<Q(2,5):break
            t/=4
        else:continue
        if len({y[i][:2] for i in F})<3 or not any(cross(sub(y[b],y[a]),sub(y[c],y[a]))[2] for a,b,c in combinations(F,3)):continue
        assert g[2]<Q(2,5)
        # Tilt toward A over B, avoiding tied heights or a corner at centroid height.
        for k in range(1,101):
            ell=[a+k*b for a,b,h in y]
            if ell[A]==ell[B]:continue
            orient=1 if ell[A]>ell[B] else -1
            scale=max(abs(x) for x in ell)
            margin=min(1-max(y[i][2] for i in range(len(y)) if i not in (A,B)),Q(1,2)-g[2])
            delta=orient*margin/(16*scale)
            z=[h+delta*b for (_,_,h),b in zip(y,ell)]
            gc=g[2]+delta*(g[0]+k*g[1]);cz=[q-gc for q in z]
            if len(set(z))!=len(z) or 0 in cz:continue
            assert cz[A]>cz[B]>max(abs(q) for i,q in enumerate(cz) if i not in (A,B))
            for stretch in [2**e for e in range(48)]:
                q=[(a,b,stretch*h) for (a,b,_),h in zip(y,z)]
                c=centroid(q,faces);x=[sub(w,c) for w in q]
                d=[dot(w,w) for w in x]
                if not d[A]>d[B]>max(z for i,z in enumerate(d) if i not in (A,B)):continue
                if dot(x[B],sub(q[A],q[B]))<=0:continue
                unstable=[i for i,r in enumerate(x) if all(dot(r,sub(w,q[i]))<0 for j,w in enumerate(q) if j!=i)]
                if len(unstable)!=2:continue
                den=lcm(*(r.denominator for vec in q for r in vec))
                ints=[tuple(int(r*den) for r in vec) for vec in q];common=gcd(*(i for v in ints for i in v))
                return [[d//common for d in row] for row in ints]
    raise AssertionError('No finite exact construction')

def check(archive,examples,emit):
    raw=archive.read_bytes()
    assert sha256(raw).hexdigest()=='1aed97eba686d572c1288ea2fd7e1bad49a0c23cd04a0069e192fe5a207f8e01'
    with ZipFile(BytesIO(raw)) as z:
        fixture=json.loads(z.read('marked-cores.json'))['shared_physical_fixture']
        with ZipFile(BytesIO(z.read('gomboc-chain-chart-atlas.zip'))) as atlas:
            ids=[a['layout'] for a in json.loads(atlas.read('orders.json'))]
            with ZipFile(BytesIO(atlas.read('optimal-volume-templates.zip'))) as setup:maps=json.loads(setup.read('e17dual_setup.json'))['maps']
    assert len(set(ids))==len(ids)==549
    total=0
    for layout in ids:
        fs=maps[layout];ed=edges(fs);assert len(ed)==17
        for e in ed:
            disjoint=sum(set(e).isdisjoint(f) for f in fs)
            degree_sum=sum(v in pair for v in e for pair in ed)
            assert disjoint==len(fs)+2-degree_sum and disjoint>0
        total+=len(ed)
    assert total==9333
    row=next(q for q in fixture['realizations'] if q['layout']==166)
    perm=row['core_labels']+row['tips']
    fs=[[perm.index(i) for i in f] for f in maps[166]]
    p=[tuple(map(Q,v)) for v in fixture['core']+row['endpoints']]
    convex(p,fs);assert (5,7) in edges(fs)
    output=[]
    for a,b in ((5,7),(7,5)):
        q=make(p,fs,a,b);convex(q,fs)
        cg=centroid(q,fs);x=[sub(r,cg) for r in q]
        radii=[dot(v,v) for v in x]
        assert radii[a]>radii[b]>max(h for i,h in enumerate(radii) if i not in (a,b))
        assert dot(x[b],sub(q[a],q[b]))>0
        # Strictly unstable if all other corners lie on the descending side.
        peaks=[i for i,v in enumerate(x) if max(dot(v,sub(w,q[i])) for j,w in enumerate(q) if j!=i)<0]
        assert a in peaks and len(peaks)==2
        output.append(dict(atlas=166,peak=a,runner=b,strictly_unstable=peaks,integers=q))
    if emit:examples.write_text(json.dumps(output,indent=1))
    assert json.loads(examples.read_bytes())==output
    print('PASS all 18,666 ordered edges in 549 layouts have a disjoint facet.')
    print('PASS both orders of the same marked edge on two integer projective images of layout 166, each with exactly two strictly unstable corners.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    ap=argparse.ArgumentParser();ap.add_argument('archive',type=Path);ap.add_argument('examples',type=Path);ap.add_argument('--emit',action='store_true')
    args=ap.parse_args();check(args.archive,args.examples,args.emit)
