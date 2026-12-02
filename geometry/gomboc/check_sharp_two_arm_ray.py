"""Exact checks for the four-step / two-step opposite-ray bound.

Run with python -S check_sharp_two_arm_ray.py. Only Fraction and integers
are used. Coefficients in each polynomial start at the constant term.
"""

from fractions import Fraction as Q


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    result = [0] * max(len(p), len(q))
    for term in (p, q):
        for i, value in enumerate(term):
            result[i] += value
    return trim(result)


def scale(p, value):
    return trim(value * a for a in p)


def subtract(p, q):
    return add(p, scale(q, -1))


def multiply(p, q):
    if not p or not q:
        return []
    result = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return trim(result)


def power(p, n):
    result = [1]
    for _ in range(n):
        result = multiply(result, p)
    return result


def remainder(p, divisor):
    while len(p) >= len(divisor):
        quotient_term = Q(p[-1], divisor[-1])
        shift = [0] * (len(p) - len(divisor))
        p = subtract(p, shift + scale(divisor, quotient_term))
    return p


def evaluate(p, x):
    value = 0
    for a in reversed(p):
        value = a + x * value
    return value


def interval(p, left, right):
    lower = upper = 0
    for a in reversed(p):
        products = (left * lower, right * lower, left * upper, right * upper)
        lower, upper = a + min(products), a + max(products)
    return lower, upper


def chebyshev(n, x):
    previous, current = [1], x
    for _ in range(1, n):
        previous, current = current, subtract(scale(multiply(x, current), 2), previous)
    return current


def main():
    w = [0, 1]
    sextic = [5, 3, 0, -20, 0, 0, 12]
    terms = [a for a in sextic if a]
    assert sum(a * b < 0 for a, b in zip(terms, terms[1:])) == 2
    assert evaluate(sextic, 1) == 0
    # T5(z^3) - T3(z^5) = z^3 F(z^2).
    composed = []
    for exponent, coefficient in enumerate(sextic):
        composed = add(composed, scale(power(w, 2 * exponent + 3), coefficient))
    assert subtract(chebyshev(5, power(w, 3)), chebyshev(3, power(w, 5))) == composed
    left, right = Q(82, 100), Q(83, 100)
    assert evaluate(sextic, left) > 0 > evaluate(sextic, right)
    for _ in range(80):
        middle = (left + right) / 2
        if evaluate(sextic, middle) > 0:
            left = middle
        else:
            right = middle

    numerator = power(w, 5)
    denominator = subtract([3], scale(numerator, 4))
    assert evaluate(denominator, right) > 0
    lower = left**5 / evaluate(denominator, left)
    upper = right**5 / evaluate(denominator, right)
    assert Q(26886098885036, 10**14) < lower < upper < Q(26886098885037, 10**14)

    # Signed horizontal endpoint coordinates from cos(4 delta), cos(2 tau).
    long_x = multiply(power(w, 6), add([1], subtract(scale(power(w, 6), 8),
                                                   scale(power(w, 3), 8))))
    short_x = multiply(numerator, subtract(scale(numerator, 2), [1]))
    long_y_squared = subtract(power(w, 12), power(long_x, 2))
    short_y_squared = subtract(power(w, 10), power(short_x, 2))
    long_displacement = add(multiply(denominator, long_x), numerator)
    short_displacement = add(multiply(denominator, short_x), numerator)
    assert interval(long_displacement, left, right)[1] < 0
    assert interval(short_displacement, left, right)[0] > 0
    assert interval(long_y_squared, left, right)[0] > 0
    assert interval(short_y_squared, left, right)[0] > 0
    # Opposite transverse signs give a segment crossing. This squared
    # collinearity test is unambiguous with the preceding displacement signs.
    cross_difference = subtract(multiply(power(long_displacement, 2), short_y_squared),
                                multiply(power(short_displacement, 2), long_y_squared))
    assert remainder(cross_difference, sextic) == []

    cos_beta_squared = multiply(numerator, power(denominator, 2))
    assert interval(cos_beta_squared, left, right)[0] > Q(81, 100)
    c_bound, cosine_floor = Q(269, 1000), Q(9, 10)
    fraction = (Q(1, 3) - c_bound) * cosine_floor / (1 - c_bound * cosine_floor)
    assert fraction == Q(579, 7579) and fraction > Q(76, 1000)
    print("PASS: 0.26886098885036 < C < 0.26886098885037")
    print("PASS: sharp planar segment and outside-prefix weight > 579/7579")


if __name__ == "__main__":
    main()
