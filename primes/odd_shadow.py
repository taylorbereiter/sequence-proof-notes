"""Check squarefree matching by maximum weight ideals of (k-2)-sets.

The implementation generates no rank-k source integers.
"""

from bisect import bisect_right
from collections import deque
from math import isqrt


def odd_primes(limit):
    return [p for p in range(3, limit + 1, 2)
            if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def ideal_weights(x, thresholds):
    k = len(thresholds)
    assert k >= 3
    primes = odd_primes(x // thresholds[-1])
    nodes = {}

    def visit(stop, tail, value):
        m = len(tail)
        if m == k - 2:
            # tail is in descending index order. Its last index is the
            # number of odd primes strictly below its minimum.
            limit = x // value
            s = tail[-1]
            pairs = 0
            for j in range(1, s):
                pairs += bisect_right(primes, limit // primes[j], 0, j)
            nodes[tail] = pairs - 1
            return
        cap = x // (value * thresholds[k-m-1])
        stop = bisect_right(primes, cap, 0, stop)
        for i in range(k-m-3, stop):
            visit(i, tail + (i,), value * primes[i])

    visit(len(primes), (), 1)
    return nodes


def maximum_weight_ideal(nodes, return_ideal=False):
    labels = {tail: i for i, tail in enumerate(nodes)}
    s, t = len(nodes), len(nodes) + 1
    positive = sum(max(v, 0) for v in nodes.values())
    graph = [[] for _ in range(len(nodes) + 2)]

    def edge(a, b, capacity):
        forward = [b, capacity, None]
        backward = [a, 0, forward]
        forward[2] = backward
        graph[a].append(forward)
        graph[b].append(backward)

    for tail, weight in nodes.items():
        i = labels[tail]
        if weight > 0:
            edge(s, i, weight)
        if weight < 0:
            edge(i, t, -weight)
        for j, v in enumerate(tail):
            if v > (tail[j+1] + 1 if j+1 < len(tail) else 0):
                before = tail[:j] + (v-1,) + tail[j+1:]
                edge(i, labels[before], positive + 1)
    flow = 0
    while flow < positive:
        level = [-1] * len(graph)
        level[s] = 0
        queue = deque([s])
        while queue:
            u = queue.popleft()
            for v, capacity, _ in graph[u]:
                if capacity and level[v] < 0:
                    level[v] = level[u] + 1
                    queue.append(v)
        if level[t] < 0:
            break
        cursor = [0] * len(graph)

        def push(u, amount):
            if u == t:
                return amount
            while cursor[u] < len(graph[u]):
                e = graph[u][cursor[u]]
                v, capacity, backward = e
                if capacity and level[v] == level[u] + 1:
                    sent = push(v, min(amount, capacity))
                    if sent:
                        e[1] -= sent
                        backward[1] += sent
                        return sent
                cursor[u] += 1
            return 0

        while True:
            sent = push(s, positive - flow)
            if not sent:
                break
            flow += sent
    defect = positive - flow
    if not return_ideal:
        return defect
    reachable = {s}
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for v, capacity, _ in graph[u]:
            if capacity and v not in reachable:
                reachable.add(v)
                queue.append(v)
    witness = {tail for tail, i in labels.items() if i in reachable}
    assert sum(nodes[tail] for tail in witness) == defect
    return defect, witness


def check(thresholds):
    assert thresholds[:3] == [1, 3, 21]
    for k in range(3, len(thresholds)):
        for x in [thresholds[k] - 1, thresholds[k]]:
            weights = ideal_weights(x, thresholds[:k])
            defect = maximum_weight_ideal(weights)
            print(k, x, len(weights), defect, flush=True)
            assert defect == int(x == thresholds[k])
            if k == 6 and defect == 1:
                assert len(weights) == 613 and sum(weights.values()) == 1
                scores = [sum(weight for u, weight in weights.items()
                              if all(a <= b for a, b in zip(u, v))) for v in weights]
                assert max(scores) == -1


if __name__ == "__main__":
    check([1, 3, 21, 357, 8151, 286143, 13441645, 759170555, 51136200753])
