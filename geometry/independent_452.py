"""Check all weak lattice disks of 452 points by triangle bisectors and bit-board square counts."""
from itertools import combinations
from math import gcd


def disk_maximum(n=452):
    # Here 41 points on each coordinate axis in each direction would suffice.
    # At the origin, rank n lies strictly inside radius 20.
    sites = [(x,y,x*x+y*y) for x in range(-20,21) for y in range(-20,21)]
    threshold = sorted(s for _,_,s in sites)[n-1]
    assert threshold < 17**2  # Every candidate within sqrt(2) of this outer radius is in the box.
    sites = [p for p in sites if p[2] <= threshold+2 or (p[2]-threshold-2)**2 <= 8*threshold]
    annulus = [p for p in sites if (p[2]-threshold-2)**2 <= 8*threshold]
    triangles, valid, sets = set(), 0, set()
    for a,b,c in combinations(annulus,3):
        x,y,s = a
        h,k,t = b
        u,v,w = c
        p,q,A = h-x,k-y,t-s
        r,z,B = u-x,v-y,w-s
        D, X, Y = 2*(p*z-r*q), A*z-B*q, p*B-r*A
        if D<0: D,X,Y=-D,-X,-Y
        if D==0 or not 0 <= 2*Y <= 2*X <= D:
            continue
        div = gcd(D,gcd(X,Y))
        # The triple sets the radius as well as the center.
        X,Y,D = X//div,Y//div,D//div
        radius_key = D*s-2*X*x-2*Y*y
        key = X,Y,D,radius_key
        if key in triangles: continue
        triangles.add(key)
        indicators = [D*ss-2*X*xx-2*Y*yy-radius_key for xx,yy,ss in sites]
        inside_count = sum(i<0 for i in indicators)
        on = [p for p,i in zip(sites,indicators) if i==0]
        take = n-inside_count
        if not 1<=take<=len(on):continue
        valid += 1
        inside = sum(encode(p) for p,i in zip(sites,indicators) if i<0)
        bits = [encode(p) for p in on]
        for pick in combinations(bits,take):sets.add(inside+sum(pick))
    print("n-th squared radius at origin:",threshold,"annulus sites:",len(annulus),
          "retained center/radius pairs:",valid,"distinct choices:",len(sets),flush=True)
    maximum=max(square_count(mask) for mask in sets)
    print("Maximum with arbitrary boundary subsets:",maximum)
    return maximum


def encode(p):
    x,y = p[:2]
    return 1 << ((y+20)*128+x+20)


def move(mask, offset):
    return mask>>offset if offset>=0 else mask<<(-offset)


def square_count(mask):
    total=0
    # Unique counterclockwise side vector with angle in [0,pi/2).
    # The square's bounding-box width equals dx+dy, at most 40.
    for dx in range(1,41):
        for dy in range(41-dx):
            h=dx+128*dy
            k=-dy+128*dx
            total+=(mask & move(mask,h) & move(mask,k) & move(mask,h+k)).bit_count()
    return total


def witness():
    disk={(x,y) for x in range(-20,21) for y in range(-20,21)
          if (16*x-5)**2+(16*y-6)**2<=36637}
    assert len(disk)==452 and (-5,11) in disk and (12,3) not in disk
    changed=disk-{(-5,11)}|{(12,3)}
    value=square_count(sum(encode(p) for p in changed))
    ordered=sum((x-v+y,y+u-x) in changed and (u-v+y,v+u-x) in changed
                for x,y in changed for u,v in changed)
    assert ordered == 4*value+452
    print("Changed set:",len(changed),"points,",value,"squares.")
    return value


if __name__=="__main__":
    lower=witness()
    upper=disk_maximum()
    assert (upper,lower)==(18453,18454)
