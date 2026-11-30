"""Standalone rational check of the 15/16 tetrahedron bound."""
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import json


def rooted_signature(p):
    def branch(i):
        return tuple(sorted(branch(j) for j in range(1,4) if p[j-1]==i))
    return branch(0)


def scalar_value(coords,p,bits,delta,multipliers):
    a,b,c,d,z=coords
    v=coords[:4]
    ell=1-delta
    residual=ell*sum(v)+delta*a
    forms=[residual**2-9*delta**2*a*a,
           (ell*residual-3*delta**2*z)**2-9*delta**2*a*a]
    forms.extend(x*x-a*a for x in (b,c,d,z))
    for i,(j,mode) in enumerate(zip(p,bits),1):
        if mode==0:
            forms.append(2*v[i]*(v[i]-v[j]))
        else:
            for k in range(13):
                t=F(k,12)
                forms.append((ell*v[i])**2-((1-t)*v[i]+t*v[j]-delta*z)**2)
    assert len(forms)==len(multipliers)
    return sum(x*y for x,y in zip(forms,multipliers))


def determinant(a):
    n=len(a)
    out=0
    for p in permutations(range(n)):
        term=1
        for i in range(n):term*=a[i][p[i]]
        inversions=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        out+=(-1)**inversions*term
    return out


def replay(path):
    assert __debug__
    info=json.loads(path.read_bytes())
    delta=F(info['delta'])
    assert delta==F(1,16)
    seen={}
    for key,m in info['trees'].items():
        p1,p2,p3,*bits=map(int,key.split(','))
        p=(p1,p2,p3)
        assert len(bits)==3 and set(bits)<={0,1}
        assert all(0<=j<i for i,j in enumerate(p,1))
        assert all(type(x) is int and x>=0 for x in m)
        sig=rooted_signature(p)
        saved,done=seen.setdefault(sig,(p,set()))
        assert saved==p and tuple(bits) not in done
        done.add(tuple(bits))
        basis=[[int(j==i) for j in range(5)] for i in range(5)]
        q=lambda v:scalar_value(v,p,bits,delta,m)
        diag=[q(v) for v in basis]
        # Polarize the scalar form at the five coordinate vectors.
        matrix=[[diag[i] if j==i else
                 (q([a+b for a,b in zip(u,v)])-diag[i]-diag[j])/F(2)
                 for j,v in enumerate(basis)] for i,u in enumerate(basis)]
        assert all(determinant([row[:k] for row in matrix[:k]])>0 for k in range(1,6))
    required={rooted_signature(p) for p in product(range(1),range(2),range(3))}
    assert set(seen)==required and len(required)==4
    assert all(branches==set(product(range(2),repeat=3)) for _,branches in seen.values())
    print('PASS: all four rooted tree types, all 32 edge choices, all 160 exact principal minors.')


if __name__=='__main__':replay(Path(__file__).with_name('shifted-1-16.json'))
