"""Necessary radius ratio for an edge budget, and edge floor at a given ratio."""
from fractions import Fraction as Q
from math import ceil, isqrt
from check_sharp_cap_increment import increment_upper

PI_LOW=Q(333,106)
SCALE=10**9


def ceil_grid(x):
    return Q(ceil(x*SCALE),SCALE)


def parameters(k):
    z=(k-1)/(k+1)
    # Twice atanh(z), bounding the positive tail by a geometric series.
    terms=12
    log_upper=ceil_grid(2*(sum(z**(2*j+1)/(2*j+1) for j in range(terms)) +
                          z**(2*terms+1)/((2*terms+1)*(1-z*z))))
    increment=ceil_grid(increment_upper(k))
    first=ceil(PI_LOW**2/(2*log_upper))
    return first, log_upper, increment


def impossible(k,v,params):
    first, log_upper, increment=params
    for n in range(first,v+1):
        sqrt_upper=Q(isqrt(2*n*SCALE**2)+1,SCALE)
        if 1-1/k+log_upper*sqrt_upper/PI_LOW+(v-n)*increment>=2:
            return False
    return True


def edge_floor(k):
    params=parameters(k)
    low,high=0,16
    while impossible(k,high,params):
        low,high=high,2*high
    while high-low>1:
        mid=(low+high)//2
        if impossible(k,mid,params):low=mid
        else: high=mid
    return 2*high-2


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    # Centered Sloan-phase designs with beta=1/40 have K^4 = 11/9.
    assert Q(11,9)<Q('1.052')**4
    # Independent fixed-budget check for the radius used in this application.
    assert impossible(Q('1.052'),288,parameters(Q('1.052')))
    for t in ('1.048','1.052','1.075','1.10','1.105','1.11','1.15','1.20','1.25','1.50','1.75','2','2.25','2.5','3'):
        k=Q(t)
        print(t,edge_floor(k),flush=True)
