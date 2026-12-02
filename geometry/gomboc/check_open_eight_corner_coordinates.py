"""Exact coordinates and the admissible interval for an explicit non-affine direction."""
from fractions import Fraction as F
from itertools import combinations

FACES = ((1,9,3),(1,3,5),(6,3,9),(1,5,9),(6,8,7,5,3),(6,9,2,0,8),
         (7,4,2,9,5),(7,8,0,4),(0,2,4))
# Atlas specimen, represented in the affine frame of chain labels 2,6,8,7.
REFERENCE = ((F(-1,9),F(2,3),0),(F(167,195),F(-63,26),F(279,130)),(0,0,0),
             (F(151,113),F(-1661,791),F(1395,791)),(F(-151,1647),F(755,2196),F(93,244)),
             (F(151,631),F(-2265,2524),F(4185,2524)),(1,0,0),(0,0,1),(0,1,0),(F(4,9),F(-5,3),0))

def det(x,a,b,c):
    u,v,w=([y-z for y,z in zip(p,x)] for p in (a,b,c))
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3]) for i in range(3))

def main():
    if not __debug__:raise RuntimeError('Enable assertions.')
    a,b,c,d,u,v,w=(F(4,9),F(-5,3),F(151,113),F(-1661,791),F(1359,2524),F(-151,732),F(93,244))
    assert [REFERENCE[i]for i in (9,3,5,4)]==[(a,b,0),(c,d,1-c-d),(u*a,u*b,1-u*(a+b)),(v*a,v*b,w)]
    assert sum(1 for f in FACES if {2,6,8}<=set(f) and 7 not in f)==1
    assert det(*(REFERENCE[i]for i in (2,6,8,7)))==1
    shifted=list(REFERENCE);shifted[3]=(c+1,d,-c-d)
    left=[];right=[]
    for face in FACES:
        # Every cyclic triple retains the same oriented plane and strictly separates outside vertices.
        direction=None
        for tri in combinations(face,3):
            for i in range(len(REFERENCE)):
                ids=(*tri,i);p=det(*(REFERENCE[k]for k in ids));q=det(*(shifted[k]for k in ids));delta=q-p
                if i in face:
                    assert p==q==0;continue
                assert p
                if direction is None:direction=1 if p>0 else -1
                assert direction*p>0
                if delta:
                    root=-F(p,delta)
                    (left if root<0 else right).append(root)
    assert max(left)==F(-81189,216734) and min(right)==F(1395,791)
    print('PASS affine frame and seven parameter formulas.')
    print('The explicit c-direction preserves the full reference face lattice exactly on',max(left),'< h <',min(right))
    print('These endpoints concern incidence. The positive excluded neighborhood for the prize is qualitative.')

if __name__=='__main__':main()
