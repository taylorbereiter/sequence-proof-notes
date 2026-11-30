"""Certified lower comparison primes for the A006992 normalized limit."""

from fractions import Fraction

from check_bertrand_ratio import consecutive_prime, prime


def main():
    lower = 2
    for _ in range(51):
        lower = consecutive_prime(2 * lower, -1)
    assert lower == 1_368_988_217_600_167
    upper_bound = Fraction(lower, 2**52)

    # Each comparison prime is strictly below twice its predecessor. Its
    # congruence class makes the candidate minus one easy to factor on replay.
    last = 340
    for n in range(53, last + 1):
        step = 1 << max(1, n - 68)
        candidate = (2 * lower - 2) // step * step + 1
        while not prime(candidate):
            candidate -= step
        assert lower < candidate < 2 * lower
        lower = candidate

    log_bound = 225
    assert Fraction(11, 4)**log_bound < lower
    c = Fraction(46**5, 1_597_530_000_000 - 1)
    assert c < Fraction(13, 100_000)
    # If log(b_n) grows by at least 2/5 per step, integral comparison bounds
    # the reciprocal-fifth-power sum by the first summand plus this integral.
    tail = c * (Fraction(1, log_bound**5) + Fraction(5, 8 * log_bound**4))
    lower_bound = Fraction(lower, 2**last) * (1 - tail)
    assert Fraction(303_976_447_924, 10**12) < lower_bound
    assert upper_bound < Fraction(303_976_447_925, 10**12)
    print(f"Comparison prime at index {last}: {lower}")
    print("Certified 0.303976447924 < lim b_n/2^n < 0.303976447925")


if __name__ == "__main__":
    main()
