"""Find symbolic divisor-sum witnesses for GIMPS's November 2026 prime list."""

from functools import cache

from check_multiperfect_preimages import prove_large_prime


EXPONENTS = (
    2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203,
    2281, 3217, 4253, 4423, 9689, 9941, 11213, 19937, 21701, 23209, 44497,
    86243, 110503, 132049, 216091, 756839, 859433, 1257787, 1398269,
    2976221, 3021377, 6972593, 13466917, 20996011, 24036583, 25964951,
    30402457, 32582657, 37156667, 42643801, 43112609, 57885161, 74207281,
    77232917, 82589933, 136279841,
)


@cache
def subset(length, target):
    if target == 0:
        return ()
    if length == 0 or target < 0 or target > sum(EXPONENTS[:length]):
        return None
    d = EXPONENTS[length-1]
    rest = subset(length-1, target-d)
    if rest is not None:
        return rest+(d,)
    return subset(length-1, target)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    missing = []
    for i, p in enumerate(EXPONENTS):
        chosen = subset(i, p-1)
        if chosen is None:
            missing.append(p)
        else:
            assert len(set(chosen)) == len(chosen) and sum(chosen) == p-1
            print(f"P={p}: " + "+".join(map(str, chosen)))
    assert missing == [2, 5, 7, 521, 756839]
    # P=2 and 5: sigma(5)=6 and sigma(7*61)=496.
    m = 2**521 - 1
    s = 4
    for _ in range(519):
        s = (s*s - 2) % m
    assert s == 0  # Lucas-Lehmer for the prime exponent 521
    q = 2**513*m - 1
    prove_large_prime(q, [2, m], {2, m})
    assert q != 127 and (127+1)*(q+1) == 2**520*m
    print("47 even witnesses, 3 additional odd witnesses, 50 positive cases")


if __name__ == "__main__":
    main()
