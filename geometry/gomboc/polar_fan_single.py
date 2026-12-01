"""Verify a farthest-source singleton obstruction on the 17-edge atlas type 186."""
from fractions import Fraction as F
from itertools import combinations
from polar_pair_prism import opposition, solve, check_map186


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0])


def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))


def body(intercepts,eps):
    a,b,c=intercepts
    vertices=[(1,0,0),(0,1,0),(0,0,1),(a,0,0)]
    for j in range(6):
        p=F(j,5)
        phi=sum(max(0,p-F(i,5)) for i in range(1,5))
        u=1/(1-eps*phi)
        vertices.append((0,b*p*u,c*(1-p)*u))
    planes=[((-1,0,0),0),((0,-1,0),0),((0,0,-1),0),((1,1,1),1)]
    for j in range(5):
        s=F(j*(j+1),10)
        A=eps*(j-s)
        B=-eps*s
        planes.append(((-1/a,-(1-A)/b,-(1-B)/c),-1))
    facets=[(1,2,4,5,6,7,8,9),(0,2,4,3),(0,3,9,1),(0,1,2)]
    facets.extend((3,j,j+1) for j in range(4,9))
    actual=set()
    for ids in combinations(range(9),3):
        try:
            v=tuple(solve([planes[i][0] for i in ids],[planes[i][1] for i in ids]))
        except StopIteration:
            continue
        if all(dot(n,v)<=d for n,d in planes):
            actual.add(v)
    assert actual==set(vertices)
    for f,(n,d) in zip(facets,planes):
        assert set(f)=={i for i,v in enumerate(vertices) if dot(n,v)==d}
    interior=tuple(sum(v[i] for v in vertices)/F(10) for i in range(3))
    volume=F(0)
    moment=[F(0)]*3
    for f in facets:
        v=vertices[f[0]]
        for k in range(1,len(f)-1):
            w,x=vertices[f[k]],vertices[f[k+1]]
            tetra=abs(det(minus(v,interior),minus(w,interior),minus(x,interior)))/6
            assert tetra>0
            volume+=tetra
            for i in range(3):
                moment[i]+=tetra*(interior[i]+v[i]+w[i]+x[i])/4
    center=tuple(s/volume for s in moment)
    normals=[tuple(F(t)/(d-dot(n,center)) for t in n) for n,d in planes]
    return normals


def check(eps):
    params=(F(7,11),F(3,7),F(5,12))
    k=params[0]*params[1]*params[2]
    z=[(1-k*a)/(4*(1-k)) for a in params]
    S=sum(z)
    B=sum(v/a for v,a in zip(z,params))
    assert (1-S)*(3+B/(B-1))==F(10070287,9150687)>F(11,10)
    old=[tuple((-1/z[i] if i==j else 0) for j in range(3)) for i in range(3)]
    old.extend([(1/(1-S),)*3,tuple(-1/(a*(B-1)) for a in params)])
    direction=(9,-8,-8)
    # The rational polar coordinate change T=I+v v^T induces this metric.
    beta=2+dot(direction,direction)
    assert beta==211
    old_norms=[dot(r,r)+beta*dot(r,direction)**2 for r in old]
    assert old_norms[4]>max(old_norms[:4])
    normals=body(params,eps)
    squared=[dot(r,r)+beta*dot(r,direction)**2 for r in normals]
    h=squared.index(max(squared))
    assert h==6 and squared.count(squared[h])==1
    choices=[]
    for ids in combinations([i for i in range(9) if i!=h],4):
        try:
            weights=opposition(normals[h],[normals[i] for i in ids])
        except StopIteration:
            continue
        if min(weights)>=0:
            choices.append(weights[ids.index(3)] if 3 in ids else F(0))
    assert choices and min(choices)>F(11,10)
    print('Floor sector',h-4,'is uniquely farthest. Minimum opposing top coefficient:',min(choices))
    return min(choices)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    check_map186()
    check(F(1,100000))
