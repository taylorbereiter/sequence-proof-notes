"""Check Reshetov's 16- and 17-wall systems, allowing arbitrary supporting offsets."""
from itertools import combinations
from check_reshetov_directions import dot, cross

# Integer measurements from Appendix B of Reshetov's paper (tables n16 and n17).
WALLS = {"16":[[6,-7,-60],[8,-29,-46],[8,-42,-20],[-23,34,88],[-5,3,80],[-3,79,0],[-18,82,-25],[-1,-23,72],[6,-56,29],[8,-57,5],[3,14,-63],[1,-44,57],[0,47,-50],[-3,33,74],[0,32,-60],[-1,60,-37]],"17":[[0,-11,92],[49,0,-39],[-79,4,-41],[-89,1,-21],[70,0,3],[-52,2,-63],[69,0,20],[63,-1,41],[64,0,-18],[20,0,-52],[-95,1,4],[-91,-11,36],[29,-8,79],[28,8,85],[50,-3,62],[-94,12,35],[-21,1,-71]]}
AXES = {'16': (1000,-60,-210), '17': (-158,1000,-210)}


def check(key):
    n=WALLS[key]
    u=AXES[key]
    for a,b in combinations(n,2):
        e=cross(a,b)
        assert not any(e) or dot(u,e)!=0
    hits=[0,0]
    for a,b,c in combinations(n,3):
        rays=[cross(b,c),cross(c,a),cross(a,b)]
        det=dot(a,rays[0])
        if det==0:continue
        if det>0:rays=[tuple(-z for z in ray) for ray in rays]
        assert all(dot(normal,ray)<=0 for normal in (a,b,c) for ray in rays)
        products=[dot(u,ray) for ray in rays]
        if max(products)<0 or min(products)>0:
            assert all(dot(e,f)>=0 for e,f in combinations(rays,2))
            hits[int(min(products)>0)]+=1
    assert hits=={'16':[119,49],'17':[101,96]}[key]
    print(key,'walls, exact cone checks at opposite ends',hits)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for key in WALLS:check(key)
