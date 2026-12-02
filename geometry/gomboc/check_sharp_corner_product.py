"""Exact tests of the coordinate-product threshold at every simple atlas corner."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from math import prod
from pathlib import Path
from zipfile import ZipFile
import argparse,json

INPUT='14a4fc9451e4764d5b84d0ac2533d6638d69471d12e823201bbe68a939831486'
def read_archive(path):
    raw=Path(path).read_bytes()
    if sha256(raw).hexdigest()!=INPUT:raise ValueError('atlas digest mismatch')
    with ZipFile(BytesIO(raw))as z:
        points=json.loads(z.read('points.json'))
        with ZipFile(BytesIO(z.read('optimal-volume-templates.zip')))as old:
            faces=json.loads(old.read('e17dual_setup.json'))['maps']
    return [(int(k),points[k],faces[int(k)])for k in sorted(points,key=int)]

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def det(a,b,c):return dot(a,cross(b,c))
def edges(fs):return sorted({tuple(sorted((i,f[j-1])))for f in fs for j,i in enumerate(f)})

def normalize(points,o,neighbors):
    a,b,c=(sub(points[i],points[o])for i in neighbors)
    d=det(a,b,c);assert d
    dual=(cross(b,c),cross(c,a),cross(a,b));sign=1 if d>0 else -1
    pts=[tuple(sign*dot(z,sub(x,points[o]))for z in dual)for x in points]
    assert all(min(x)>=0 for x in pts)
    assert all(pts[k]==tuple(abs(d)*int(j==i)for j in range(3))for i,k in enumerate(neighbors))
    return abs(d),pts

def walls(pts,fs):
    out=[]
    for f in fs:
        a,b,c=(pts[i]for i in f[:3]);n=cross(sub(b,a),sub(c,a));h=dot(n,a)
        ds=[h-dot(n,p)for p in pts]
        s=1 if next(t for t in ds if t)>0 else -1
        assert all((v==0 if j in f else s*v>0)for j,v in enumerate(ds))
        out.append((tuple(s*x for x in n),s*h))
    return out

def radical(a,b,D):
    """Sign of a+b sqrt(D), using only integers."""
    if not b or D==0:return (a>0)-(a<0)
    if b<0:return -radical(-a,-b,D)
    if a>=0:return 1
    diff=b*b*D-a*a
    return (diff>0)-(diff<0)

def edge_polynomial(x,y,d):
    u,v,w=sub(y,x);a,b,c=x
    return (81*u*v*w,81*(a*v*w+b*u*w+c*u*v),81*(a*b*w+a*c*v+b*c*u),81*a*b*c-4*d**3)

def edge_exceeds(x,y,d):
    A,B,C,D=edge_polynomial(x,y,d)
    if D>0 or A+B+C+D>0:return True
    if not A:
        if B>=0 or C<=0 or 2*B+C>=0:return False
        return 4*B*D-C*C<0
    discriminant=B*B-3*A*C
    if discriminant<=0:return False
    sign=1 if A>0 else -1
    # The unique possible strict interior maximum is t=(-B-sqrt(discriminant))/(3A).
    if sign*radical(-B,-1,discriminant)<=0 or sign*radical(-B-3*A,-1,discriminant)>=0:return False
    return radical(2*B**3-9*A*B*C+27*A*A*D,2*discriminant,discriminant)>0

def face_candidates(planes):
    for n,h in planes:
        if h<=0 or min(n)<=0:continue
        v=tuple(F(h,3*ni)for ni in n)
        if all(dot(w,v)<=g for w,g in planes):yield v

def edge_point(x,y,d,bits):
    # The logarithm of the product is concave wherever all coordinates are positive.
    # Repeated bisection of the derivative also handles endpoint extrema.
    A,B,C,D=edge_polynomial(x,y,d)
    if any(a==b==0 for a,b in zip(x,y)):return x
    lo=0;den=1
    for j in range(bits):
        med=2*lo+1;den*=2
        lo=med if 3*A*med*med+2*B*med*den+C*den*den>0 else med-1
    return tuple(F(den*a+lo*(b-a),den) for a,b in zip(x,y))

def classify(pts,d,es,planes):
    limit=4*d**3
    for p in pts:
        if 81*prod(p)>limit:return 'point',p
    faces=list(face_candidates(planes))
    for p in faces:
        if 81*prod(p)>limit:return 'point',p
    for i,j in es:
        if edge_exceeds(pts[i],pts[j],d):
            for bits in (24,48,96,192):
                p=edge_point(pts[i],pts[j],d,bits)
                if 81*prod(p)>limit:return 'point',p
            raise AssertionError('could not isolate an interior point of a positive interval')
    # The exact vertex, face and edge tests have proved max <= threshold.
    # Additionally seek a single rational supporting-plane certificate for that result.
    for bits in (24,48,96):
        cand=faces+pts+[edge_point(pts[i],pts[j],d,bits)for i,j in es]
        p=max(cand,key=prod);assert min(p)>0
        normal=[F(1,3*v)for v in p]
        h=max(dot(normal,x)for x in pts)
        q=tuple(d*t/h for t in normal)
        if 4*prod(q)>=3:return 'plane',q
    return 'algebraic',None

def census(archive):
    rows=[];stats=Counter();by=Counter();crossed=Counter()
    for no,points,faces in read_archive(archive):
        es=edges(faces);states=set()
        vol=sum(abs(det(*(sub(points[i],points[0])for i in (f[0],f[k],f[k+1]))))for f in faces if 0 not in f for k in range(1,len(f)-1))
        for o in range(len(points)):
            ns=sorted({b if a==o else a for a,b in es if o in (a,b)})
            if len(ns)!=3:continue
            d,pts=normalize(points,o,ns);planes=walls(pts,faces)
            old=0;single=False;available=0
            for f,(n,h)in zip(faces,planes):
                disjoint=o not in f and set(ns).isdisjoint(f)
                if disjoint:available+=1
                hit=h>0 and min(n)>0 and 4*d**3*prod(n)>=3*h**3
                single|=hit
                if disjoint and hit:old+=1
            typ,vec=classify(pts,d,es,planes)
            sharp=typ!='point';direct=4*d>=3*vol
            assert (not old or single)and(not single or sharp)and(not sharp or direct)
            if typ=='point':vec=tuple(F(v,d)for v in vec)
            rows.append([no,o,typ,[str(v)for v in vec]if vec else None])
            stats['corners']+=1;stats['marks']+=available;stats['marked_corners']+=bool(available)
            stats['old_marks']+=old;stats['old_corners']+=bool(old);stats['all_face_corners']+=single
            stats['sharp_corners']+=sharp;stats['direct_corners']+=direct;stats['algebraic']+=typ=='algebraic'
            for k,v in (('old',old),('all_faces',single),('sharp',sharp),('direct',direct)):
                if v:states.add(k)
            crossed[bool(old),sharp,direct]+=1
        by.update(states)
    assert len(read_archive(archive))==549 and stats['marks']==7850
    return rows,dict(sorted(stats.items())),dict(sorted(by.items())),crossed

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    ap=argparse.ArgumentParser();ap.add_argument('archive');ap.add_argument('--output',type=Path);args=ap.parse_args()
    rows,stats,by,crossed=census(args.archive)
    print('corners and marked pairs',stats);print('reference solids',by);print('corner cross-check',crossed)
    if args.output:args.output.write_text(json.dumps(dict(rows=rows,stats=stats,layouts=by),separators=(',',':')))
