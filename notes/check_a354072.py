"""Exact preimages of the even perfect numbers at selected Mersenne exponents.

Requires Python 3.8+. The optional --reference input is the plain b-file
for OEIS A146542. No network requests or third-party packages are used.
"""
import argparse
from collections import Counter
from itertools import combinations
from math import prod, gcd, isqrt
from pathlib import Path

def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def mersenne_prime(p):
    if p == 2:
        return True
    if not trial_prime(p):
        return False
    m = (1 << p) - 1
    s = 4
    for _ in range(p - 2):
        s = (s*s - 2) % m
    return s == 0


def quadratic_power(n, c, e):
    """Coefficients of X^e modulo (n, X^2 - cX + 1), constant first."""
    def mul(u, v):
        a, b = u
        h, k = v
        return ((a*h - b*k) % n, (a*k + b*h + b*k*c) % n)

    result = (1, 0)
    base = (0, 1)
    while e:
        if e % 2:
            result = mul(result, base)
        base = mul(base, base)
        e //= 2
    return result


def check_prime(n, m, c):
    assert n % 2 and (n + 1) % m == 0 and (m - 1)**2 > n
    assert gcd(n, c*c - 4) == 1
    assert quadratic_power(n, c, n + 1) == (1, 0)
    _, linear = quadratic_power(n, c, (n + 1) // m)
    assert gcd(n, linear) == 1


def integer_root(n, k):
    lo = 1 << ((n.bit_length() - 1) // k)
    hi = 2 * lo
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def exceptional_prime_powers(p, exponents):
    """Find odd prime powers q^k, k>=2, such that sigma(q^k)=M*2^j."""
    m = (1 << p) - 1
    terms = []
    # Odd sigma entails even k, j=0. The only possible base is floor(M^(1/k)).
    power = 9
    k = 2
    while power < m:
        q = integer_root(m, k)
        if q % 2 and (q**(k+1)-1)//(q-1) == m:
            assert q < 10**9, 'Additional primality certificate required'
            if trial_prime(q):
                terms.append((q, k, 0))
        k += 2
        power *= 9
    # For odd k>=3, q+1 must be a power of two. Enumerate every Mersenne q.
    for u in exponents:
        q = (1 << u) - 1
        power = q**3
        k = 3
        while power < (m << (p-1)):
            s = (q*power-1)//(q-1)
            odd = s // (s & -s)
            if odd == m:
                terms.append((q, k, (s & -s).bit_length() - 1))
            power *= q*q
            k += 2
    return terms


def classify(n, m):
    if n < 1000:
        return ('prime' if trial_prime(n) else 'composite'), 0
    for divisor in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        if n % divisor == 0:
            return 'composite', -divisor
    for a in (2, 3, 5, 7, 11, 13, 17, 19):
        if pow(a, n-1, n) != 1:
            assert 1 < a < n
            return 'composite', a
    for c in range(3, 128):
        try:
            check_prime(n, m, c)
        except AssertionError:
            continue
        return 'prime', c
    raise AssertionError(f'No conclusive certificate for {n}')


def calculate(p, exponents):
    m = (1 << p) - 1
    assert mersenne_prime(p)
    powers = exceptional_prime_powers(p, exponents)
    counts = Counter({0: 1})
    for d in exponents:
        counts.update({s+d: v for s, v in counts.items() if s+d <= p-1})
    even = counts[p-1]
    certified = {}
    composites = Counter()
    for s in counts:
        j = p-1-s
        if j == 0:
            continue
        kind, a = classify((m << j)-1, m)
        if kind == 'prime':
            certified[j] = a
        else:
            composites[a] += 1
    odd = {j: counts[p-1-j] for j in certified}
    preimages = {}
    higher = 0
    for k in range(len(exponents)+1):
        for ds in combinations(exponents, k):
            j = p-1-sum(ds)
            if j == 0 or j in certified:
                rest = prod((1 << d)-1 for d in ds)
                base = 1 << (p-1) if j == 0 else (m << j)-1
                x = base * rest
                assert x not in preimages
                preimages[x] = (p, '2^'+str(p-1) if j == 0 else f'L({p},{j})', ds)
            for q, exponent, j0 in powers:
                if j0 == j and all(q != (1 << d)-1 for d in ds):
                    x = q**exponent * prod((1 << d)-1 for d in ds)
                    assert x not in preimages
                    preimages[x] = (p, f'{q}^{exponent}', ds)
                    higher += 1
    assert len(set(preimages)) == len(preimages) == even + sum(odd.values()) + higher
    print(f'P={p} even={even} odd={sum(odd.values())+higher} total={len(preimages)}', flush=True)
    print('  j, coefficient, multiplicity:', sorted((j, c, odd[j]) for j, c in certified.items()), flush=True)
    print('  Composite witnesses (0: trial, -d: divisor, +a: Fermat):', sorted(composites.items()), flush=True)
    return preimages


def main():
    if not __debug__:
        raise RuntimeError('Certificates require assertions; run without -O.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('powers', type=int, nargs='*')
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--extend-through', type=int, choices=(1279,2203,2281),
                        help='check every relevant perfect number and verify the indexed prefix')
    parser.add_argument('--write-terms', type=Path, help='write the factored indexed extension as TSV')
    args = parser.parse_args()
    if args.extend_through is not None and (args.powers or not args.reference):
        parser.error('--extend-through requires --reference and takes no manual powers')
    if args.write_terms and args.extend_through is None:
        parser.error('--write-terms requires --extend-through')
    prior = []
    if args.reference:
        for row in args.reference.read_text().splitlines():
            if row.strip() and not row.startswith('#'):
                idx, number = map(int,row.split())
                if idx <= 99:
                    assert idx == len(prior)+1
                    prior.append(number)
    powers = args.powers or [521,607,1279]
    limit = args.extend_through or max(powers)
    exponents = [i for i in range(2,limit+8) if mersenne_prime(i)]
    if args.extend_through is not None:
        powers = exponents
        assert len(prior) == 99 and powers[-1] == limit
        # For x <= N_limit < 2^(2*limit-1), sigma(x) <= x(1+log2(x)).
        upper = (2*limit) << (2*limit-1)
        assert upper < 10**1500 and upper < 1 << (2*(limit+8)-2)
    all_terms = {}
    known_terms = set()
    for p in powers:
        out = calculate(p, [d for d in exponents if d < p])
        assert not all_terms.keys() & out.keys()
        all_terms.update(out)
        if p <= 607:
            known_terms.update(out)
        if args.reference:
            print('  listed in supplied A146542 data:', len(set(prior) & out.keys()), flush=True)
    if args.extend_through is not None:
        terms = sorted(all_terms)
        assert known_terms == set(prior) and terms[:99] == prior
        print(f'Exact previous 99 rows and ordered extension through index {len(terms)} verified.')
        if args.write_terms:
            with args.write_terms.open('w',encoding='utf8',newline='\n') as f:
                f.write('index\tperfect_exponent\tbase_factor\tMersenne_exponents\n')
                for index, x in enumerate(terms[99:],100):
                    p, base, ds = all_terms[x]
                    f.write(f'{index}\t{p}\t{base}\t'+','.join(map(str,ds))+'\n')


if __name__ == '__main__':
    main()
