"""Enclose every vertex comparison for the sharp 16-sided regular pyramid."""
from fractions import Fraction as Q
from math import factorial


def exact(x):
    return Q(x), Q(x)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def sub(a,b):
    return a[0]-b[1],a[1]-b[0]


def mul(a,b):
    products=[x*y for x in a for y in b]
    return min(products),max(products)


def arctangent(x):
    terms=[(-1)**i*x**(2*i+1)/(2*i+1) for i in range(11)]
    return sum(terms[:10]),sum(terms)


def thresholds():
    # Machin's identity and the alternating arctangent/sine series.
    pi=sub(mul(exact(16),arctangent(Q(1,5))),mul(exact(4),arctangent(Q(1,239))))
    assert 3<pi[0]<pi[1]<Q(13,4)
    def sin_pi(mult,den):
        assert 0<2*mult<den
        x,y=[z*mult/den for z in pi]
        def series(z,k):
            return sum((-1)**i*z**(2*i+1)/factorial(2*i+1) for i in range(k))
        return series(x,8),series(y,9)
    differences=[
        sub(mul(exact(4),sin_pi(1,13)),sin_pi(5,13)),
        sub(mul(exact(4),sin_pi(1,15)),sin_pi(9,30)),
        sub(sin_pi(5,14),mul(exact(4),sin_pi(1,14))),
        sub(sin_pi(11,26),mul(exact(8),sin_pi(1,26))),
        sub(sin_pi(9,34),mul(exact(8),sin_pi(1,34))),
    ]
    assert all(lo>Q(8,10000) for lo,hi in differences)
    print('PASS five strict sine inequalities for all exceptional sizes and monotonic tails.')


def run():
    thresholds()
    # Half-angle formulas give 4 cos²(pi/8)-2 = 2-4 sin²(pi/8) = sqrt(2).
    cosine=(Q(92387953,10**8),Q(92387954,10**8))
    sine=(Q(38268343,10**8),Q(38268344,10**8))
    c0,c1=[4*x*x-2 for x in cosine]
    s1,s0=[2-4*x*x for x in sine]
    assert 0<c0 and c0*c0<2<c1*c1
    assert 0<s0 and s0*s0<2<s1*s1
    rim=[]
    x,y=exact(1),exact(0)
    for i in range(16):
        rim.append((x,y,exact(0)))
        x,y=sub(mul(x,cosine),mul(y,sine)),add(mul(y,cosine),mul(x,sine))
    assert x[0]<=1<=x[1] and y[0]<=0<=y[1]
    p=Q(31,32)
    height=Q(1,8)
    vertices=rim+[(exact(p),exact(0),exact(height))]
    center=[exact(p/4),exact(0),exact(height/4)]
    unstable=[]
    for i,v in enumerate(vertices):
        adj=[(i-1)%16,(i+1)%16,16] if i<16 else range(16)
        signs=[]
        for j in adj:
            comparison=exact(0)
            for a,b,c in zip(v,vertices[j],center):
                comparison=add(comparison,mul(sub(a,c),sub(b,a)))
            lo,hi=comparison
            assert hi<0 or lo>0
            signs.append(hi<0)
        if all(signs):
            unstable.append(i)
    assert len(unstable)==8 and 16 not in unstable
    print('PASS eight strictly unstable base vertices',unstable,'and a non-unstable apex.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    run()
