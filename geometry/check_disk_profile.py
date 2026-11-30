"""Check the alternating-disk integral and the finite residue conditions."""
from fractions import Fraction
from itertools import product
from math import asin, cos, exp, log, pi, sqrt


def hopf_integral(t, order):
    # First coordinate is absolute spherical height; the other uses azimuth.
    azimuth = [cos((j + .5) * pi/(2*order)) for j in range(order)]
    total = 0.
    for j in range(order):
        a = (j + .5)/order
        radius = sqrt(1-a*a)
        first = exp(t)/(1+a)**2
        total += sum(min(first,exp(-t)/(1+radius*v)**2) for v in azimuth)
    return total / order**2


def planar_integral(t, order):
    # Use independent points in the unit disk for the opposite vertices.
    # Their squared radii are uniform; integrate the relative angle exactly.
    cutoff = 2*exp(-t)
    total = 0.
    for i in range(order):
        a = (i+.5)/order
        for j in range(order):
            b = (j+.5)/order
            x = (cutoff-a-b)/(2*sqrt(a*b))
            if x >= 1:
                total += 1
            elif x > 0:
                total += 2*asin(x)/pi
    return exp(t)/2*total / order**2


def check_integrals():
    # Exact rational lower bound for the curvature constant, using pi<22/7.
    assert Fraction(13,4)/Fraction(22,7)-1 == Fraction(3,88)
    assert Fraction(5,8) == 2*(Fraction(1,2)-Fraction(1,32))*Fraction(2,3)
    for t in (-1,-.5,-.125,0,.125,.5,1):
        a,b = hopf_integral(t,400),planar_integral(t,400)
        assert abs(a-b)<.0002
        if t==0:
            assert abs(a-(1-2/pi))<.00004
        if abs(t)>log(2):
            # The larger pair of disk constraints is then redundant.
            assert abs(a-.5*exp(-abs(t)))<.00005
        print(f"log area ratio {t: .3f}: spherical {a:.7f}, planar {b:.7f}")


def check_quotient(q):
    points = list(product(range(q),repeat=2))
    def idx(x,y):
        return (x%q)*q + y%q
    labels = []
    for x,y in points:
        row=[]
        for u,v in points:
            # Next edge's far vertices k=h+i(h-g), l=g+i(h-g).
            row.append((idx(u-v+y,v+u-x),idx(x-v+y,y+u-x)))
        labels.append(row)
    n=len(points)
    n_edge=n_both=unequal=0
    for w in product(range(3),repeat=n):
        support=[i for i in range(n) if w[i]>0]
        if not support:continue
        edge_ok=all(w[labels[g][h][0]]==w[g] and w[labels[g][h][1]]==w[h]
                    for g in support for h in support)
        if not edge_ok:continue
        n_edge+=1
        if len({w[j] for j in support})!=1:unequal+=1
        passed=True
        for g in support:
            sums=[0]*n
            for h in support:
                sums[labels[g][h][0]]+=w[h]
            if any(total>2*w[k] for k,total in enumerate(sums)):
                passed=False;break
        if not passed:continue
        n_both+=1
        assert len({w[j] for j in support})==1
        cx,cy=points[support[0]]
        subgroup={((points[j][0]-cx)%q,(points[j][1]-cy)%q) for j in support}
        assert all(((-y)%q,x%q) in subgroup for x,y in subgroup)
        assert all(((x-u)%q,(y-v)%q) in subgroup
                   for x,y in subgroup for u,v in subgroup)
    assert n_both=={2:14,3:20}[q]
    if q==2:assert unequal>0
    print(f"mod {q}: {3**n-1} nonzero weight vectors,"
          f" {n_edge} edge-invariant, {n_both} also pass the diagonal cap.")


if __name__=="__main__":
    check_integrals()
    check_quotient(2)
    check_quotient(3)
