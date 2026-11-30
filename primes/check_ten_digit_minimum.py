"""Check Gallardo's minimum with all ten decimal digit frequencies prime."""
from collections import Counter
from itertools import permutations
from math import gcd, isqrt, prod


def prime_by_trial(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


candidate = 100112233445566877989
counts = Counter(str(candidate))
assert len(counts) == 10 and all(prime_by_trial(h) for h in counts.values())

# A complete factorization of candidate - 1 and a unit of that exact order.
# Lagrange's theorem then forces the multiplicative group modulo candidate
# to have at least candidate - 1 elements, which proves candidate prime.
factors = {2: 2, 3: 4, 563: 1, 2143: 1, 9901: 1, 25866193: 1}
assert all(prime_by_trial(p) for p in factors)
assert prod(p**e for p, e in factors.items()) == candidate - 1
assert gcd(10, candidate) == 1 and pow(10, candidate - 1, candidate) == 1
assert all(pow(10, (candidate - 1) // p, candidate) != 1 for p in factors)

# At widths <= 20, each digit would have to occur exactly twice at width
# 20, giving digit sum 90. At width 21 one digit occurs three times.
# If it is zero, the digit sum is still 90. Find the least possible number
# for each of the other repeated digits by placing the least nonzero digit
# first and then sorting the rest.
def least_word(extra_digit):
    digits = sorted("00112233445566778899" + extra_digit)
    digits.remove("1")
    return "1" + "".join(digits)


assert all(int(least_word(digit)) > candidate for digit in "23456789")
prefix = "100112233445566"
assert least_word("1") == prefix + "778899"
assert str(candidate).startswith(prefix)
earlier = sorted({
    int(prefix + "".join(suffix))
    for suffix in permutations("778899")
    if int(prefix + "".join(suffix)) < candidate
})
assert len(earlier) == 31
assert all(n % 2 == 0 or pow(2, n - 1, n) != 1 for n in earlier)
print("Certified minimum:", candidate)
print("Smaller 21-digit candidates requiring individual compositeness checks:", len(earlier))
