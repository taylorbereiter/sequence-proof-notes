"""Exact verifier for the antipodal support condition of a centered polytope."""
from verify import canonical_form, positive_definite
import itertools
import json
from pathlib import Path
import sys


def add(matrix, left, right, scalar):
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            matrix[i][j] += scalar*(left[i]*right[j]+right[i]*left[j])


def walk(par, node, eyes, hypotheses, tally):
    n=len(eyes)
    if len(node)==2:
        h,children=node
        if type(h)!=int or not 0<=h<n or len(children)!=n:
            raise ValueError("invalid branch")
        for i, child in enumerate(children):
            right=[a+3*b for a,b in zip(eyes[h],eyes[i])]
            walk(par,child,eyes,hypotheses+[(eyes[h],right)],tally)
        return
    if len(node)!=1 or len(node[0])!=len(hypotheses):
        raise ValueError("missing multipliers")
    matrix=[[0]*n for _ in range(n)]
    for (left,right),mu in zip(hypotheses,node[0]):
        if type(mu)!=int or mu<0:
            raise ValueError("invalid multiplier")
        add(matrix,left,right,mu)
    if not positive_definite(matrix):
        raise ValueError("failed positive definiteness")
    tally[0]+=1


if __name__=='__main__':
    file,n=sys.argv[1],int(sys.argv[2])
    allshapes={canonical_form(t) for t in itertools.product(*(range(i) for i in range(1,n)))}
    seen=set()
    eyes=[[int(i==j) for j in range(n)] for i in range(n)]
    tally=[0]
    for key,node in json.loads(Path(file).read_text()).items():
        par=tuple(map(int,key.split(',')))
        shape=canonical_form(par)
        if len(par)!=n-1 or shape in seen: raise ValueError("wrong or duplicate tree")
        seen.add(shape)
        shadows=[(eyes[i],[a-b for a,b in zip(eyes[i],eyes[p])]) for i,p in enumerate(par,1)]
        walk(par,node,eyes,shadows,tally)
    if seen!=allshapes:raise ValueError("missing shapes")
    print(f"PASS: {len(allshapes)} rooted trees, {tally[0]} integer positive-definiteness certificates.")
