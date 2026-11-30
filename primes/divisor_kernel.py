"""Compute first failing divisibility cutoffs using prefix products of prime powers."""

from collections import deque
from itertools import product
from math import isqrt, prod


def primes_through(n):
    flags = bytearray([1]) * (n + 1)
    flags[:2] = b'\0\0'
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((n - p*p) // p + 1)
    return [p for p in range(2, n+1) if flags[p]]


def kernel(x, thresholds, squarefree):
    k = len(thresholds)
    pmax = x // thresholds[k-1]
    primes = primes_through(pmax)
    blocks = []
    for p in primes:
        q = p
        while q <= pmax:
            blocks.append((q, p))
            if squarefree:
                break
            q *= p
    blocks.sort()
    minprod = [1]
    for v in primes[:k]:
        minprod.append(minprod[-1] * v)
    rows = []

    def visit(stop, value, used, chosen):
        remaining = k - len(chosen)
        if not remaining:
            rows.append((value, chosen))
            return
        if len(minprod) <= remaining:
            return
        cap = x // (value * thresholds[remaining-1])
        for i in range(remaining - 1, stop):
            q, p = blocks[i]
            if q > cap or value * q * minprod[remaining-1] > x:
                break
            if p not in used:
                visit(i, value*q, used | {p}, chosen + ((q,p),))

    visit(len(blocks), 1, set(), ())
    return sorted(rows)


def divisors(row, chosen, squarefree):
    if squarefree:
        return tuple(row // q for q, _ in chosen)
    powers = []
    for q, p in chosen:
        opts = []
        while q > 1:
            opts.append(q)
            q //= p
        powers.append(opts)
    return tuple(prod(a) for i in range(len(powers))
                 for a in product(*(powers[:i] + powers[i+1:])))


def augment(row, graph, assigned):
    todo = deque([row])
    prev = {row: None}
    rights = {}
    while todo:
        n = todo.popleft()
        for d in graph[n]:
            if d in rights:
                continue
            rights[d] = n
            if d not in assigned:
                while d is not None:
                    n = rights[d]
                    assigned[d] = n
                    d = prev[n]
                return None
            if assigned[d] not in prev:
                prev[assigned[d]] = d
                todo.append(assigned[d])
    assert len(prev) > len(rights)
    assert {d for n in prev for d in graph[n]} == rights.keys()
    return sorted(prev)


def first_failure(x, thresholds, squarefree):
    rows = kernel(x, thresholds, squarefree)
    graph, assigned = {}, {}
    for n, chosen in rows:
        graph[n] = divisors(n, chosen, squarefree)
        witness = augment(n, graph, assigned)
        if witness is not None:
            assert len(assigned) == len(graph) - 1 == len(set(assigned.values()))
            assert all(d in graph[m] for d, m in assigned.items())
            return n, len(graph), len(witness)
    return None


def compute(last, squarefree):
    thresholds = [1,3]
    guide = primes_through(20*last*last)
    for k in range(2, last + 1):
        x = thresholds[-1] * guide[2*k-1] * 6 // 5
        while True:
            solution = first_failure(x, thresholds, squarefree)
            if solution is not None:
                n, rows, witness = solution
                print(k, n, x, rows, witness, flush=True)
                thresholds.append(n)
                break
            x = x * 3 // 2
    return thresholds


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--last", type=int, default=8)
    parser.add_argument("--distinct", action="store_true")
    args = parser.parse_args()
    compute(args.last, not args.distinct)
