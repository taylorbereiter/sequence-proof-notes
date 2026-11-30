"""Exact counts, rational certificates, and checks for the lattice-walk asymptotics."""

from collections import Counter
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from math import comb, isqrt


OEIS_START = (
    1, 1, 5, 19, 217, 1451, 26041, 249705, 6116209, 76432627, 2373097921,
    36562658573, 1374991573825, 25188442156333, 1112491608614933,
    23620069750701091, 1198207214200181217, 28930659427538020915,
    1657461085278025906081, 44848606508761385855085,
)


def exact_walks_by_waits(dimensions, length):
    """Map j to the number of closed walks with exactly j stationary steps."""
    coeffs = [1]
    histogram = {}
    for m in range(length // 2 + 1):
        if m:
            numerator = sum(
                ((dimensions + 1) * j - m) * comb(m, j) ** 2 * coeffs[m - j]
                for j in range(1, m + 1)
            )
            coefficient, remainder = divmod(numerator, m)
            assert remainder == 0 and coefficient >= 0
            coeffs.append(coefficient)
        histogram[length - 2 * m] = comb(length, 2*m) * comb(2*m, m) * coeffs[m]
    return histogram


def stepwise_histogram(dimensions, length):
    """Independent small-case enumeration, with no generating functions."""
    origin = (0,) * dimensions
    current = Counter({(origin, 0): 1})
    for _ in range(length):
        following = Counter()
        for (pos, waits), count in current.items():
            following[pos, waits+1] += count
            for i in range(dimensions):
                for sign in (-1, 1):
                    other = list(pos)
                    other[i] += sign
                    following[tuple(other), waits] += count
        current = following
    return {j: current[origin, j] for j in range(length % 2, length + 1, 2)}


def rational_bessel_bounds(u, degree=44):
    """Bounds for I0(u) and u I1(u) - I0(u), from nonnegative tails."""
    assert 0 < u < 2
    x = u*u/4
    term = Q(1)
    total = Q(1)
    root_series = Q(-1)
    for m in range(1, degree+1):
        term *= x/(m*m)
        total += term
        root_series += (2*m-1)*term
    next_term = term*x/(degree+1)**2
    # For m >= degree+1 each succeeding term has ratio below 1/2,
    # even after multiplication by (2m-1).
    return (total, total+2*next_term), (
        root_series, root_series+2*(2*degree+1)*next_term,
    )


def rational_exp_bounds(x):
    assert 0 <= x <= 1
    term = total = Q(1)
    for m in range(1, 65):
        term *= x/m
        total += term
    return total, total+2*term*x/65


def rational_sqrt_bounds(q):
    scale = 10**58
    numerator = isqrt(q.numerator*scale**2//q.denominator)
    return Q(numerator, scale), Q(numerator+1, scale)


def check_digits(label, lower, upper, prefix):
    before, after = prefix.split(".")
    scale = 10**len(after)
    expected = int(before+after)
    assert expected <= lower*scale < upper*scale < expected+1
    print(f"{label:7s} {prefix}...  ({len(after)} certified decimals)")


def rational_correction_bounds(u_lo, u_hi, exp_lo, exp_hi, sign):
    """Enclose b_s(1) after separating its positive and negative terms."""
    v_lo, v_hi = u_lo*u_lo-1, u_hi*u_hi-1
    # Round outwards before powering to keep the intermediate rationals small.
    scale = 10**57
    exp_lo = Q((exp_lo*scale).__floor__(), scale)
    exp_hi = Q((exp_hi*scale).__ceil__(), scale)
    # The ratio is (E^2-s)/(E^2+s). Take endpoint extrema for either parity.
    ratios = [(x*x-sign)/(x*x+sign) for x in (exp_lo, exp_hi)]
    t_lo, t_hi = u_lo/2, u_hi/2
    w_lo, w_hi = t_lo*min(ratios), t_hi*max(ratios)
    # K3=2, K4=4V-2V^2 on the diagonal.
    # b = -1/6 + 1/(2V) - 5/(6V^3) + w/V^2 - (t^2+w)/(2V).
    lo = (-Q(1,6) + 1/(2*v_hi) - 5/(6*v_lo**3)
          + w_lo/v_hi**2 - (t_hi*t_hi+w_hi)/(2*v_lo))
    hi = (-Q(1,6) + 1/(2*v_lo) - 5/(6*v_hi**3)
          + w_hi/v_lo**2 - (t_lo*t_lo+w_lo)/(2*v_hi))
    return lo, hi


def certify_constants():
    u_lo = Q("1.60827947172687926694483730999768138851649234941753964")
    u_hi = u_lo+Q(1, 10**53)
    assert rational_bessel_bounds(u_lo)[1][1] < 0 < rational_bessel_bounds(u_hi)[1][0]
    t_lo, t_hi = u_lo/2, u_hi/2
    vroot_lo = rational_sqrt_bounds(u_lo*u_lo-1)[0]
    vroot_hi = rational_sqrt_bounds(u_hi*u_hi-1)[1]
    e_lo, e_hi = rational_exp_bounds(Q(1))
    f_lo = rational_bessel_bounds(u_lo)[0][0]
    f_hi = rational_bessel_bounds(u_hi)[0][1]
    exp_lo, exp_hi = rational_exp_bounds(t_lo)[0], rational_exp_bounds(t_hi)[1]
    check_digits("u", u_lo, u_hi, "1.60827947172687926694483730999768138851649234941753")
    check_digits("d", f_lo/(t_hi*e_hi), f_hi/(t_lo*e_lo),
                 "0.80471040591952022066254583319306187954695575177184")
    check_digits("c_even", (exp_lo+1/exp_hi)/vroot_hi, (exp_hi+1/exp_lo)/vroot_lo,
                 "2.12946224998808159475495497306365599718457961959704")
    check_digits("c_odd", (exp_lo-1/exp_lo)/vroot_hi, (exp_hi-1/exp_hi)/vroot_lo,
                 "1.41895599765442326065627853417221407413518559467607")
    for sign, prefix in [(1, "0.21996603302676890047722162727838323923728658386134"),
                         (-1, "0.16486493118744464626260941152800468318734615281920")]:
        lo, hi = rational_correction_bounds(u_lo, u_hi, exp_lo, exp_hi, sign)
        check_digits("-b_even" if sign == 1 else "-b_odd", -hi, -lo, prefix)


def bessel_moments(u):
    """Numerical I0(u), u I1(u) / I0(u)."""
    x = u*u/4
    term = total = D(1)
    weighted = D(0)
    m = 0
    while term > D("1e-65"):
        m += 1
        term *= x/(m*m)
        total += term
        weighted += 2*m*term
    return total, weighted/total


def saddle(alpha):
    a, b = D(0), D(1)
    while bessel_moments(b)[1] < alpha:
        b *= 2
    for _ in range(205):
        mid = (a+b)/2
        if bessel_moments(mid)[1] < alpha:
            a = mid
        else:
            b = mid
    return (a+b)/2


def compare(dimensions, length):
    r, k = D(dimensions), D(length)
    alpha = k/r
    u = saddle(alpha)
    t = u/2
    v = u*u-alpha*alpha
    k3 = 2*u*u - 2*alpha*v
    k4 = 4*u*u - 2*v*v - 2*alpha*k3
    sign = 1 if length % 2 == 0 else -1
    a = t.exp()+sign*(-t).exp()
    w = t*(t.exp()-sign*(-t).exp())/a
    correction = (1/(12*alpha) + k4/(8*v*v) - 5*k3**2/(24*v**3)
                  + k3*w/(2*v*v) - (t*t+w)/(2*v))
    leading = (k/D(1).exp())**length * bessel_moments(u)[0]**dimensions
    leading *= (2/u)**length * (alpha/v).sqrt() * a
    counts = exact_walks_by_waits(dimensions, length)
    total = sum(counts.values())
    relative_error = D(total)/leading-1

    probability = D(2)/a  # coefficient before t^j/j! with the chosen parity
    total_variation = D(0)
    covered_mass = D(0)
    tv_constant = D(0)
    mean_h = k3*w/(2*v*v) - (t*t+w)/(2*v)
    for j in range(max(length, 120)+1):
        if j % 2 == length % 2:
            covered_mass += probability
            total_variation += abs(D(counts.get(j, 0))/D(total)-probability)
            h_j = k3*j/(2*v*v)-j*j/(2*v)
            tv_constant += probability*abs(h_j-mean_h)/2
        probability *= t/(j+1)
    total_variation = (total_variation + 1 - covered_mass)/2
    residual = relative_error - correction/r
    print(f"{dimensions:4d} {length:4d} {correction: .10f} {r*relative_error: .10f}"
          f" {r*r*residual: .10f} {r*total_variation:.10f} {tv_constant:.10f}")
    assert abs(residual) < abs(relative_error)
    assert abs(r*total_variation-tv_constant) < D("0.01")


def main():
    getcontext().prec = 68
    for n, target in enumerate(OEIS_START):
        assert sum(exact_walks_by_waits(n, n).values()) == target
    for dimensions in range(1, 5):
        for length in range(8):
            assert exact_walks_by_waits(dimensions, length) == stepwise_histogram(dimensions, length)
    print("Matched A328716(0..19) and 32 independent walk histograms.")
    certify_constants()
    print("   r    k    correction    r*(T/L-1)  r^2*(T/L-1-b/r)  r*TV        TV constant")
    for r, k in [(40,40),(41,41),(100,100),(101,101),(200,200),(201,201),
                 (80,40),(82,41),(60,90),(62,93)]:
        compare(r, k)


if __name__ == "__main__":
    main()
