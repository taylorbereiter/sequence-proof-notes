"""Exact lower edge bounds from several angular paths and from routing spherical area."""
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, isqrt

from compact_radius_floor import parameters, PI_LOW, SCALE


def upper_sqrt(x):
    return Q(isqrt(x.numerator*SCALE*SCALE//x.denominator)+1, SCALE)


def lower_turn(length):
    """Lower bound for min(pi/2, 2 atan(pi/length))."""
    if length <= PI_LOW:
        return PI_LOW/2
    x = PI_LOW/length
    a = x/(1+upper_sqrt(1+x*x))
    a = Q(int(a*SCALE),SCALE)
    return 4*sum((-1)**j*a**(2*j+1)/(2*j+1) for j in range(6))


def routed_tree_floor(k, paths=3):
    first, log_k, addition = parameters(k)
    @lru_cache(None)
    def length_bin(m):
        return ceil(100*upper_sqrt(2*log_k*m))
    @lru_cache(None)
    def minimum(length):
        turn = lower_turn(Q(length,100))
        return max(0,ceil(turn**2/(2*log_k))-1)
    savings=[Q(0)]
    def saving(m):
        while len(savings)<=m:
            i=len(savings)
            motion=upper_sqrt(i*(2*log_k-1+1/k**2))/PI_LOW
            # The exact positive-part saving is nondecreasing. Its earlier
            # certified lower bounds also hold at each later integer count.
            savings.append(max(savings[-1], i*addition-motion))
        return savings[m]
    # Minimize the saving over the integer possibilities. A branch can end
    # when its saving already exceeds an attainable bound of this relaxation.
    @lru_cache(None)
    def least(start, length, remaining):
        if remaining==1:
            return saving(start)
        def score(m):
            updated = length+length_bin(m)
            return saving(m)+least(minimum(updated),updated,remaining-1)
        best = score(start)
        m = start+1
        while saving(m)<best:
            best = min(best,score(m))
            m+=1
        return best
    saved = least(first-1,0,paths)
    # The first vertex is the root. All other vertices add at most 'addition'
    # apiece, before accounting for the verified saving along the chosen paths.
    return 2*ceil((1+1/k+saved)/addition)


def exp_upper(y):
    """Positive Taylor sum with geometric tail, for rational 0 <= y < 24."""
    assert 0<=y<24
    term=total=Q(1)
    for j in range(1,48):
        term=term*y/j
        total+=term
    return total+term*y/48/(1-y/49)


def transport_floor(k):
    log_k=parameters(k)[1]
    assert 0<log_k<Q(2,3)
    # A dyadic lower bracket for y, where (y+2)*exp(-y-1) = log K.
    lo,hi=Q(0),Q(22)
    for _ in range(24):
        mid=(lo+hi)/2
        if log_k*exp_upper(mid+1)<=mid+2:
            lo=mid
        else:
            hi=mid
    v=ceil((PI_LOW**2/2-2+lo*(lo+2))/(2*log_k))
    return 2*v-2


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    assert Q(11,9)<Q('1.051448')**4
    print('K, finite-path edge bound, signed-integral edge bound',flush=True)
    for text in ('1.001','1.01','1.025','1.0446','1.051448','1.052','1.10','1.105','1.108','1.11','1.15','1.20','1.25','1.5','1.75','2'):
        k=Q(text)
        paths=5 if k>=Q('1.0446') else 3
        routed=routed_tree_floor(k,paths) if k>=Q('1.01') else None
        flow=transport_floor(k) if k<=Q('1.75') else None
        print(text, routed, flow, flush=True)
