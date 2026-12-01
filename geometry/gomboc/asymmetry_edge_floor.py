"""Exact edge floors from a centroid-reflected path and a second angular route."""
from fractions import Fraction as Q
from math import ceil, factorial

from check_sharp_cap_increment import PILO
from compact_radius_floor import parameters
from routed_coverage import exp_upper, upper_sqrt


PI_LOW = Q(314159, 100000)
assert PI_LOW < PILO


def edge_floor(asymmetry):
    """Both the solid and its polar need the reported number of vertices."""
    radius_ratio = asymmetry**3
    _, log_bound, _ = parameters(asymmetry)
    first = ceil(PI_LOW**2/(2*log_bound))
    _, _, increment = parameters(radius_ratio)

    # Bound the weighted squared turns on each route before taking a square root.
    def motion_budget(power):
        return 2*power*log_bound - (asymmetry**(2*power)-1)/radius_ratio**2

    first_budget = motion_budget(1)
    quarter_turn_cost = PI_LOW**2/8

    def saving(edges, budget):
        # The positive part of xD - C sqrt(x) is nondecreasing on x >= 0.
        return max(Q(0), edges*increment-upper_sqrt(edges*budget)/PI_LOW)

    def vertices_for(first_steps):
        length = upper_sqrt(2*first_steps*log_bound)
        turn = max(Q(0), PI_LOW-length/2)
        # Splitting one arc at the equator gives at most n+1 pieces in total.
        # Both halves turn through pi/2. Find the largest feasible prefix.
        pieces = first_steps+1
        lower, upper = pieces//2, first_steps
        assert quarter_turn_cost*pieces <= log_bound*lower*(pieces-lower)
        while lower < upper:
            mid = (lower+upper+1)//2
            if quarter_turn_cost*pieces <= log_bound*mid*(pieces-mid):
                lower = mid
            else:
                upper = mid-1
        remaining = 2*log_bound - quarter_turn_cost/lower
        second_steps = max(1, ceil(turn**2/(2*remaining)))
        distinct = first_steps + second_steps - 1
        # J increases up to log(k). Use a lower exponential sum in its subtractand.
        assert exp_upper(2*remaining) <= radius_ratio**2
        exponential_part = sum((2*remaining)**j/factorial(j) for j in range(1,7))
        second_budget = 2*remaining - exponential_part/radius_ratio**2
        saved = saving(first_steps-1, first_budget) + saving(second_steps-1, second_budget)
        coverage = 1 + ceil((1 + 1/radius_ratio + saved)/increment)
        return max(distinct, coverage)

    best = vertices_for(first)
    for first_steps in range(first+1, best):
        if first_steps >= best:
            break
        best = min(best, vertices_for(first_steps))
    return best, 2*best-2


def check_seventeen_edges():
    asymmetry = Q("1.927")
    radius_cap = Q(151, 25)
    angle = Q(31, 25)
    transverse = Q(3487, 5000)
    pi_lower = Q(157, 50)

    def cosine_upper(x):
        assert 0 < x < 2
        return 1-x*x/2+x**4/24

    assert pi_lower < PI_LOW
    assert asymmetry*cosine_upper(pi_lower/7)**7 < 1
    assert asymmetry*cosine_upper((pi_lower + 2/asymmetry**2)/9)**9 < 1
    assert asymmetry**2 < radius_cap
    assert asymmetry/radius_cap < cosine_upper(angle)-angle**6/720
    assert asymmetry**3*cosine_upper(angle/9)**18 < radius_cap
    assert (1-1/radius_cap**2)/2 < transverse**2
    assert asymmetry < (2/(1+transverse))**4


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    results = {"1.01": 1768, "1.035": 478, "1.040900": 404, "1.0446": 370, "1.051448": 316,
               "1.0533": 304, "1.0537": 302,
               "1.055": 294, "1.057": 284, "1.0575": 280, "1.06": 268, "1.07": 226, "1.10": 154}
    for cap, expected_edges in results.items():
        vertices, edges = edge_floor(Q(cap))
        assert edges == expected_edges
        print(cap, vertices, edges)
    check_seventeen_edges()
    print("Every seventeen-edge candidate requires s > 1.927.")
    for beta, cap in (("0.020", "1.040900"), ("0.025", "1.051448"), ("0.0278", "1.0575")):
        amplitude = 4*Q(beta)
        assert (1+amplitude)/(1-amplitude) < Q(cap)**4
    for cap, tolerance in (("1.0446", "0.0061"), ("1.051448", "0.00286")):
        assert Q(cap)*(1+Q(tolerance))/(1-Q(tolerance)) < Q("1.0575")
    assert Q(927, 2927) > Q("0.3167")
    assert Q(575, 20575) > Q("0.0279")
    beta = Q("0.023149")
    outer, inner = Q("1.022387"), Q("0.976")
    assert outer**4 > 1+4*beta and inner**4 < 1-4*beta
    for shift, cap in ((Q("0.00271"), Q("1.0533")), (beta/(8*(1-2*beta**2/3)), Q("1.0537"))):
        assert (outer+shift)/(inner-shift) < cap
