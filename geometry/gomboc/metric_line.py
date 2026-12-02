"""Exact equilibrium counts along the final positive metric parameter of a convex solid."""
from fractions import Fraction as F
from itertools import combinations


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def form(u,m,v):
    return sum(a*dot(row,v) for a,row in zip(u,m))


def comparisons(points,faces,metric):
    """Rows are positive outward radial rises. Each list describes one vertex or dual vertex."""
    if len(metric)!=3 or any(len(row)!=3 for row in metric):
        raise ValueError("Use a symmetric positive definite 3-by-3 matrix")
    m=tuple(tuple(map(F,row)) for row in metric)
    adj=(cross(m[1],m[2]),cross(m[2],m[0]),cross(m[0],m[1]))
    if (any(m[i][j]!=m[j][i] for i,j in combinations(range(3),2))
        or min(m[0][0],adj[2][2],dot(m[0],adj[0]))<=0):
        raise ValueError("The physical metric must be positive definite")
    points=[tuple(map(F,v)) for v in points]
    wall=[]; edge_faces={}
    volume=F(0); moment=[F(0)]*3
    for k,f in enumerate(faces):
        a,b,c=(points[i] for i in f[:3])
        n=cross(sub(b,a),sub(c,a))
        heights=[dot(n,sub(p,a)) for p in points]
        if max(heights)>0:
            n=tuple(-x for x in n)
            heights=[-x for x in heights]
        assert max(heights)==0 and {i for i,h in enumerate(heights) if not h}==set(f)
        wall.append((n,dot(n,a)))
        for i,j in zip(f,(*f[1:],f[0])):
            edge_faces.setdefault(tuple(sorted((i,j))),[]).append(k)
        if 0 in f:
            continue
        origin=points[0]
        for j in range(1,len(f)-1):
            verts=[origin,a,points[f[j]],points[f[j+1]]]
            det=abs(dot(sub(verts[1],origin),cross(sub(verts[2],origin),sub(verts[3],origin))))
            assert det>0
            volume+=det
            for i in range(3):
                moment[i]+=det*sum(v[i] for v in verts)
    center=tuple(v/(4*volume) for v in moment)
    rho=[sub(x,center) for x in points]
    polar=[]
    for n,h in wall:
        height=h-dot(n,center)
        assert height>0
        polar.append(tuple(x/height for x in n))
    vertex=[[] for p in points]; face=[[] for f in faces]
    for (i,j),pair in sorted(edge_faces.items()):
        f,g=pair
        vertex[i].append(form(rho[i],m,sub(rho[j],rho[i])))
        vertex[j].append(form(rho[j],m,sub(rho[i],rho[j])))
        face[f].append(form(polar[f],adj,sub(polar[g],polar[f])))
        face[g].append(form(polar[g],adj,sub(polar[f],polar[g])))
    return face+vertex


def metric_sweep(points,faces,b12=0,b22=1,b13=0,b23=0):
    """Return exact open metric cells and their strict and weak stable/unstable counts.

    A row is (positive_lower, upper_or_None, strict_stable, strict_unstable,
    weak_stable, weak_unstable). A zero lower endpoint means the interval starts at zero.
    Weak counts include strict equilibria.
    """
    b,c,p,q=map(F,(b12,b22,b13,b23))
    determinant=c-b*b
    if determinant<=0:
        raise ValueError("The upper 2-by-2 metric block must be positive definite")
    corner=(c*p*p-2*b*p*q+q*q)/determinant
    def at(t):
        return comparisons(points,faces,((1,b,p),(b,c,q),(p,q,corner+t)))
    first,second=at(1),at(2)
    forms=[[(2*x-y,y-x) for x,y in zip(row1,row2)] for row1,row2 in zip(first,second)]
    roots={-a/d for block in forms for a,d in block if d and -a/d>0}
    cuts=[F(0),*sorted(roots),None]
    result=[]
    for lo,hi in zip(cuts,cuts[1:]):
        t=lo+1 if hi is None else (lo+hi)/2
        maxima=[max(a+d*t for a,d in block) for block in forms]
        f,v=maxima[:len(faces)],maxima[len(faces):]
        result.append((lo,hi,sum(x<0 for x in f),sum(x<0 for x in v),
                       sum(x<=0 for x in f),sum(x<=0 for x in v)))
    return result


if __name__=="__main__":
    from itertools import product
    points=list(product((-1,1),repeat=3))
    faces=((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))
    base=metric_sweep(points,faces)
    assert base==[(F(0),None,6,8,6,8)]
    rows=metric_sweep(points,faces,F(1,5),2,F(3,7),F(-2,3))
    assert rows[0][0]==0 and rows[-1][1] is None
    print("PASS cube at all diagonal axial stretches; tilted metric pencil:",len(rows),"distinct open cells.")
