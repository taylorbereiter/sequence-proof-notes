"""Test the angular increment by exact integer row counts and a parabolic integral."""
from fractions import Fraction as F
from math import atan, ceil, cos, floor, isqrt, lcm, sin, sqrt


def column(x, center, radius):
    s,t=center
    d=lcm(s.denominator,t.denominator,radius.denominator)
    rem=int(d*radius)**2-(d*x-int(d*s))**2
    if rem<0:return (1,0)
    extent=isqrt(rem)
    return -((extent-int(d*t))//d),(extent+int(d*t))//d


def increment_on_column(x,lo,hi,slope):
    if lo>hi:return 0
    a,b=slope.numerator,slope.denominator
    # The open half-plane is bx+ay>0.
    if a>0:
        new=max(0, hi-max(lo,(-b*x)//a+1)+1)
    else:
        new=max(0, min(hi,(b*x-1)//(-a))-lo+1)
    return new-(hi-lo+1 if x>0 else 0)


def profile(z,f,t):
    """Parabolic profile by integrating between its finitely many jump positions."""
    sign=1 if z>=0 else -1
    top=abs(z)
    cuts=[0.,top]
    for offset in (f+t,f-t):
        for k in range(floor(offset-top*top/2)-1,ceil(offset)+1):
            rad=2*(offset-k)
            if 0<rad<top*top:cuts.append(sqrt(rad))
    cuts=sorted(set(cuts))
    total=0.
    for a,b in zip(cuts,cuts[1:]):
        x=(a+b)/2
        total+=(b-a)*(floor(f+t-x*x/2)-floor(f-t-x*x/2)-2*t)
    return sign*total


def angular_test(L,f,s,t,z):
    R=F(L**2)+f
    # A rational slope makes every boundary predicate exact, including ties.
    slope=z/L
    larger=ceil((R+abs(t)+2)*abs(slope))+2
    observed=0
    for x in range(-larger,larger+1):
        observed+=increment_on_column(x,*column(x,(s,t),R),slope)
        observed-=increment_on_column(x,*column(x,(F(0),F(0)),R),slope)
    angle=atan(float(slope))
    scale=sqrt(float(R))
    actual=(observed-2*float(R)*(float(s)*(cos(angle)-1)+float(t)*sin(angle)))/scale
    target=profile(scale*angle,float(f),float(t))
    return actual,target


if __name__=="__main__":
    params=[
        (F(3,8),F(1,3),F(1,5),F(3,2)),
        (F(1,4),F(-2,5),F(1,4),F(3)),
        (F(1,2),F(2,5),F(-2,7),F(-5,2)),
        (F(0),F(-1,2),F(1,17),F(-5)),
    ]
    for p in params:
        print("phase, center and angular displacement:",p)
        for L in (32,128,512,2048):
            observed,predicted=angular_test(L,*p)
            print(f"L={L} observed={observed:.7f} predicted={predicted:.7f}"
                  f" difference={observed-predicted:+.7f}")
            assert abs(observed-predicted)<12/L
