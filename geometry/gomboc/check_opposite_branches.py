"""Exact, standard-library verification of the three root-arm quadratic forms."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import sys


def pivots(parents, c, weights):
    # Apply the scalar form in each coordinate of the Euclidean vectors.
    n=len(parents)
    a=[[F(0) for j in range(n)] for i in range(n)]
    def term(i,j,s):
        a[i][j]+=F(s,2)
        a[j][i]+=F(s,2)
    t=F(1,2)
    term(0,n-1,1)
    term(1,n-1,t)
    term(0,0,c)
    term(1,0,c*t)
    assert len(weights)==n-1
    for i,(p,w) in enumerate(zip(parents[1:],weights),1):
        assert 0<=p<i and w>=0
        term(i,i,w)
        term(p,i,-w)
    out=[]
    for i in range(n):
        pivot=a[i][i]
        assert pivot>0
        out.append(pivot)
        for j in range(i+1,n):
            for k in range(j,n):
                a[j][k]-=a[i][j]*a[i][k]/pivot
    return out


def arm_lengths(word):
    stack=[]
    children=[]
    for ch in word:
        if ch=='(':
            node=len(children)
            children.append([])
            if stack:children[stack[-1]].append(node)
            stack.append(node)
        else:
            assert ch==')' and stack
            stack.pop()
    assert not stack and len(children)==10
    def length(node):
        return 1+max((length(c) for c in children[node]),default=0)
    return sorted((length(c) for c in children[0]),reverse=True)


def census(words):
    assert len(words)==len(set(words))==46 and words==sorted(words)
    groups=[arm_lengths(w) for w in words]
    exceptions={i:ds for i,ds in enumerate(groups) if len(ds)>1 and ds[1]>=4}
    assert exceptions=={44:[5,4],45:[4,4]}
    assert [i for i,d in enumerate(groups) if max(d)<5]==[45]
    assert words[44]=='(((((()))))(((()))))'
    print('PASS. 44 of 46 trees have at most one arm of length four or more. Exceptions have arm lengths (5,4) and (4,4).')


def main(files):
    cases=[
        ([None,0,1,2,3],F(8,25),[F(i,2) for i in [1,2,3,5]]),
        ([None,0,0,2,3],F(8,25),[F(i,9) for i in [2,6,11,20]]),
        ([None,0,0,2,3,4],F(41,100),[F(i,22) for i in [4,16,22,33,47]]),
    ]
    for p,c,w in cases:
        factors=pivots(p,c,w)
        print('PASS. Positive rational pivots:',', '.join(map(str,factors)))
    assert (F(1,3)-F(8,25))/(F(41,100)-F(8,25))==F(4,27)
    print('PASS. A shallow contact gives mass greater than 4/27 outside each specified arm at depth four.')
    member='forty-six-survivors.json'
    if files:
        for name in files:
            f=Path(name)
            assert sha256(f.read_bytes()).hexdigest()=='3fc56299270fae99f36ef500ddb66148d2b31abd1cbf92c1fb5e3777adad75a4'
            with ZipFile(f) as z:census(json.loads(z.read(member)))
    else:
        f=Path(__file__).resolve().with_name(member)
        if f.is_file():
            data=f.read_bytes()
            assert sha256(data).hexdigest()==SURVIVORS_SHA256
            census(json.loads(data))


SURVIVORS_SHA256='19dbcdc285923b30233473726be633138ceca5f849d6044612614b5ec275eb66'
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    main(sys.argv[1:])
