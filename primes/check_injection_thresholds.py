"""Find the first integer cutoff at which the divisibility matching fails."""

from collections import deque
from itertools import product
from math import isqrt, prod


def smallest_factors(limit):
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for n in range(p * p, limit + 1, p):
                if spf[n] == n:
                    spf[n] = p
    return spf


def factor(n, spf):
    powers = []
    while n > 1:
        p = spf[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        powers.append((p, e))
    return powers


def neighbors(n, powers, kind):
    if kind in ("multiplicity", "squarefree"):
        return [n // p for p, _ in powers]
    result = []
    for omitted in range(len(powers)):
        choices = [[p ** a for a in range(1, e + 1)]
                   for i, (p, e) in enumerate(powers) if i != omitted]
        result.extend(prod(vals) for vals in product(*choices))
    return result


def augment(start, graph, matching):
    todo = deque([start])
    via = {start: None}
    seen = {}
    while todo:
        n = todo.popleft()
        for d in graph[n]:
            if d in seen:
                continue
            seen[d] = n
            if d not in matching:
                while d is not None:
                    n = seen[d]
                    matching[d] = n
                    d = via[n]
                return True
            owner = matching[d]
            if owner not in via:
                via[owner] = d
                todo.append(owner)
    assert len(via) > len(seen)
    assert seen.keys() == {d for n in via for d in graph[n]}
    return False


def first_failure(k, kind, spf):
    graph, matching = {}, {}
    for n in range(2, len(spf)):
        powers = factor(n, spf)
        rank = sum(e for _, e in powers) if kind == "multiplicity" else len(powers)
        if rank != k or (kind == "squarefree" and any(e != 1 for _, e in powers)):
            continue
        graph[n] = neighbors(n, powers, kind)
        if not augment(n, graph, matching):
            del graph[n]
            assert len(matching) == len(graph) == len(set(matching.values()))
            assert all(d in graph[m] for d, m in matching.items())
            return n
    raise ValueError("increase the search limit")


if __name__ == "__main__":
    spf = smallest_factors(1000000)
    distinct = [3, 20, 260, 5355, 173420]
    squarefree = [3, 21, 357, 8151, 286143]
    for k in range(1, 6):
        values = [first_failure(k, kind, spf)
                  for kind in ("distinct", "squarefree", "multiplicity")]
        assert values == [distinct[k - 1], squarefree[k - 1], 3 ** k]
        print(k, *values, flush=True)
