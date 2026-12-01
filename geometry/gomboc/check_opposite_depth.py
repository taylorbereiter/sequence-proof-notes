"""Verify the separating probes and optionally classify previously certified trees."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import sys


PROBES = (
    (F(1), F(3,10), [F(k,9) for k in (6,11,19,33)], [F(1,2),F(1),F(2)]),
    (F(3,2), F(29,100), [F(k,4) for k in (3,6,10,18)], [F(k,3) for k in (2,3,7)]),
    (F(1,2), F(1,3), [F(k,2) for k in (1,2,3,5)], [F(k,2) for k in (1,2,4)]),
    (F(2), F(1,3), list(map(F,(1,2,3,5))), [F(k,5) for k in (5,6,13)]),
)


def check_form(t,c,parents,weights):
    n=len(parents)
    # Dot the probe x0+t*x1 with x_last+c*x0.
    terms=[(0,n-1,1),(1,n-1,t),(0,0,c),(0,1,c*t)]
    for i,(j,w) in enumerate(zip(parents[1:],weights,strict=True),1):
        assert w>=0
        terms.extend([(i,i,w),(i,j,-w)])
    a=[[F(0) for _ in range(n)] for _ in range(n)]
    for i,j,s in terms:
        a[i][j]+=F(s)/2
        a[j][i]+=F(s)/2
    pivots=[]
    for i in range(n):
        pivots.append(a[i][i])
        assert pivots[-1]>0
        for j in range(i+1,n):
            for k in range(j,n):
                a[j][k]-=a[i][j]*a[i][k]/pivots[-1]
    return pivots


def atan_bracket(inv):
    partial=sum(F((-1)**k,(2*k+1)*inv**(2*k+1)) for k in range(16))
    return partial,partial+F(1,33*inv**33)


def cos_bounds(angle):
    # Machin's identity gives rigorous rational endpoints for pi.
    l5,h5=atan_bracket(5);l239,h239=atan_bracket(239)
    lo=angle*(16*l5-4*h239);hi=angle*(16*h5-4*l239)
    def taylor(x,n):
        term=total=F(1)
        for j in range(1,n+1):
            term*=-x*x/((2*j-1)*(2*j))
            total+=term
        return total
    return taylor(hi,11),taylor(lo,12)


def check_angle_bounds():
    delta=F(1,7)
    lower=cos_bounds(delta)[0]
    limit=F(27,100)
    assert cos_bounds((1-delta)/3)[1]**3 < limit*lower
    for d,c in [(4,limit),(5,F(354,1000)),(6,F(424,1000)),(7,F(483,1000)),(8,F(533,1000))]:
        assert cos_bounds((1+delta)/(d+1))[1]**(d+1)<c*lower
        assert cos_bounds(F(1,d))[1]**d<c


def unique_deep_arm(word):
    stack=[];arm=[];depth=[]
    for ch in word:
        if ch=='(':
            i=len(depth);depth.append(len(stack))
            arm.append(i if len(stack)<=1 else arm[stack[-1]])
            stack.append(i)
        else:
            assert ch==')'
            stack.pop()
    assert not stack and depth.count(0)==1
    return len({a for a,d in zip(arm,depth) if d>=3})==1


def main(files):
    for t,c,long,short in PROBES:
        check_form(t,c,[None,0,1,2,3],long)
        check_form(t,c,[None,0,0,2],short)
    check_angle_bounds()
    print("PASS. Eight rational positive definite forms and five depth bounds.")
    pins={
        "611801d9fe787610197dbc13dbefd5da206cda323bf22bcfd3a672aa4aa9c8c1":("six-survivors.json",6,6),
        "3fc56299270fae99f36ef500ddb66148d2b31abd1cbf92c1fb5e3777adad75a4":("forty-six-survivors.json",46,42),
    }
    for file in files:
        member,count,eligible=pins[sha256(Path(file).read_bytes()).hexdigest()]
        with ZipFile(file) as z:
            words=json.loads(z.read(member))
        assert len(set(words))==count and sum(map(unique_deep_arm,words))==eligible
        print(f"PASS. {eligible} of {count} signatures have one root child carrying all depths above two.")


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with assertions enabled")
    main(sys.argv[1:])
