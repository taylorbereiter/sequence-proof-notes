"""Certify two-exception modular obstructions for the indicated bases."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import gcd, isqrt


def prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))


def power_group(b, p):
    group = {1}
    h = b % p
    while h != 1:
        group.add(h)
        h = h * b % p
    return group


def modular_certificate(b, bound=509):
    units = [a for a in range(1, b) if gcd(a, b) == 1]
    q = next(p for p in range(b+1, 2*b+1) if prime(p))
    # Swaps modulo q guarantee at most q-2 total exceptions when L >= 2(q-1).
    needs = {(c-a,d-a) for a in units
             for c,d in combinations_with_replacement([x for x in units if x!=a],2)}
    choices = {}
    for p in range(3,bound+1):
        if not prime(p) or b % p == 0:
            continue
        H = power_group(b,p)
        h = len(H)
        if h*h < p:
            continue
        @lru_cache(None)
        def covers(ratio):
            return len({(x+ratio*y)%p for x in H for y in H}) == p
        resolved = {(u,v) for u,v in needs if u%p and v%p and covers(v*pow(u,-1,p)%p)}
        if resolved:
            choices[p] = (h, len(resolved))
            needs -= resolved
        if not needs:
            break
    if needs:
        raise ValueError((b, len(needs), sorted(needs)[:5]))
    Hmax = max((h for h,n in choices.values()), default=1)
    largest_p = max(choices, default=q)
    L0 = max(2*(q-1),q-2+2*(Hmax-1),2*Hmax)
    assert b**(L0-1)>max(q,largest_p)
    return L0,choices


def all_base4_short():
    possible = {}
    for L in range(2,13):
        repunit = (4**L-1)//3
        possible[L] = [s for s in range(L+1)
            if all(prime(repunit+2*sum(4**i for i in positions))
                   for positions in combinations(range(L),s))]
    assert possible == {L: ([0,1] if L==2 else [1] if L==3 else []) for L in range(2,13)}
    return possible


if __name__ == '__main__':
    print('Base 4 short cases (number of threes)', all_base4_short())
    for b in range(2,101):
        L,proof = modular_certificate(b)
        assert L <= 200, (b,L)
        print(b,L,' '.join(str(p) for p in proof),flush=True)
