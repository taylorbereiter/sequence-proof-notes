"""Integer wedge counts and elementary numerical checks of the tangent limit."""
from math import atan, ceil, cos, floor, isqrt, pi, sin, sqrt


def sign(number):
    return (number > 0) - (number < 0)


def tangent_count(scale, radius_fraction, center_a, center_b, slope_numerator, den=48):
    # R=scale²+f, center=(a,b)/den, slope=slope_numerator/scale.
    radius_numerator = den*scale**2 + radius_fraction
    twice_count = 0
    end = (slope_numerator*(radius_numerator+den))//(den*scale)+2
    for x in range(end+1):
        plus = (center_b+isqrt(radius_numerator**2-(den*x+center_a)**2))//den
        minus = (-center_b+isqrt(radius_numerator**2-(den*x-center_a)**2))//den
        for y in range(min(plus, minus)+1, max(plus, minus)+1):
            twice_weight = sign(-scale*x+slope_numerator*y)-sign(-x)
            twice_count += sign(plus-minus)*twice_weight
    radius = radius_numerator/den
    length = sqrt(scale**2+slope_numerator**2)
    translation = 2*radius*(center_a/den*(scale/length-1)
                            +center_b/den*slope_numerator/length)
    scaled_angle = sqrt(radius)*atan(slope_numerator/scale)
    return (twice_count/2-translation)/sqrt(radius), scaled_angle


def integral(f, b, t):
    """Integrate each constant stretch separately."""
    if t < 0:
        return -integral(f, b, -t)
    cuts = {0., t}
    for s in (f-b, f+b):
        for k in range(floor(s-t*t/2)-1, ceil(s)+1):
            if 0 < 2*(s-k) < t*t:
                cuts.add(sqrt(2*(s-k)))
    ordered = sorted(cuts)
    total = 0.
    for left, right in zip(ordered, ordered[1:]):
        y = (left+right)**2/8
        total += (right-left)*(floor(f+b-y)-floor(f-b-y)-2*b)
    return total


def check_tangent_limit():
    configurations = [(3, 11, 19), (17, -9, 5), (21, 23, -7),
                      (36, -21, 12), (46, 5, 0), (9, 0, 24)]
    for scale in (16, 64, 256, 1024):
        errors = []
        for rf, a, b in configurations:
            for slope in range(1, 9):
                actual, t = tangent_count(scale, rf, a, b, slope)
                predicted = integral(rf/48, b/48, t)
                errors.append(abs(actual-predicted))
        print(f"R near {scale**2}, {len(errors)} wedges, "
              f"largest normalized error {max(errors):.6f}")
        if scale == 1024:
            assert max(errors) < .025


def check_saturation():
    cases = 0
    for fi in range(24):
        for bi in range(-11, 12):
            f, b = fi/24, bi/24
            q = (2*b) % 1
            for t in (0.3, 0.8, 1.5, 2.2, 3.8, 5.5):
                value = integral(f, b, t)
                assert -q*t - 1e-12 <= value <= (1-q)*t+1e-12
                z = q/2 if value > 0 else (1+q)/2
                assert min(abs((b+tau)%1-z) for tau in (0, .5)) < 1e-12
                upper_in, upper_out = value + 2*t*z, value - 2*t*(1-z)
                lower_in, lower_out = -value + 2*t*(1-z), -value - 2*t*z
                assert min(upper_in, lower_in) >= -1e-12
                assert max(upper_out, lower_out) <= 1e-12
                cases += 1
    print(f"{cases} four-score saturation cases passed")


def check_fourier():
    for f, b in ((.13,.17), (.27, -.31), (.62,.25), (.81,-.1)):
        cutoff = 30000
        fourier = sum(sin(2*pi*k*b)*cos(2*pi*k*f-pi/4)/(pi*k**1.5)
                      for k in range(1, cutoff+1))
        integr = integral(f, b, 150)
        assert abs(fourier-integr) < .008
    print("Four Fresnel integrals passed the elementary quadrature comparison")


if __name__ == "__main__":
    check_tangent_limit()
    check_saturation()
    check_fourier()
