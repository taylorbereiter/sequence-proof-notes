"""Exact infinite-grid certificates for outer-totalistic von Neumann rules.

All proof checks in this module use Python integers and finite sets. The
radial table is a proposed induction invariant; its finite induction check,
not the sample used to find it, licenses all-time evaluation.
"""
from dataclasses import dataclass
from functools import cache
from itertools import product

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def update(rule, center, neighbors):
    return (rule >> (center + 2 * neighbors)) & 1


@dataclass(frozen=True)
class State:
    background: int
    exceptions: frozenset

    def bit(self, x, y):
        return self.background ^ ((x, y) in self.exceptions)

    def advance(self, rule):
        far = update(rule, self.background, 4 * self.background)
        possible = set(self.exceptions)
        for x, y in self.exceptions:
            possible.update((x + a, y + b) for a, b in STEPS)
        flipped = set()
        for x, y in possible:
            neighbors = sum(self.bit(x + a, y + b) for a, b in STEPS)
            if update(rule, self.bit(x, y), neighbors) != far:
                flipped.add((x, y))
        return State(far, frozenset(flipped))

    def population(self, n):
        return self.background * (2 * n + 1)**2 + (1 - 2 * self.background) * len(self.exceptions)


SEED = State(0, frozenset({(0, 0)}))


@cache
def actual(rule, n):
    if n == 0:
        return SEED
    return actual(rule, n - 1).advance(rule)


class Cycle:
    def __init__(self, rule, start, period):
        self.rule, self.start, self.period = rule, start, period
        assert actual(rule, start) == actual(rule, start + period)

    def state(self, n):
        phase = n if n < self.start else self.start + (n - self.start) % self.period
        return actual(self.rule, phase)

    def population(self, n):
        return self.state(n).population(n)

    def diag(self, n, d):
        return self.state(n).bit(d, d)


class Radial:
    def __init__(self, rule, start, period, depth, pattern, background):
        self.rule, self.start, self.period, self.depth = rule, start, period, depth
        self.pattern, self.background = pattern, background

    def key(self, n, r):
        return (n % self.period, r % self.period, min(r, self.depth), min(n-r, self.depth))

    def shell(self, n, r):
        if r > n:
            return self.background[n % self.period]
        return self.pattern[self.key(n, r)]

    def validate(self):
        t, p, d = self.start, self.period, self.depth
        s = actual(self.rule, t)
        assert s.background == self.background[t % p]
        for x in range(-t, t + 1):
            for y in range(-t, t + 1):
                if s.bit(x, y) != self.shell(t, abs(x) + abs(y)):
                    return False
        for phase in range(p):
            b = self.background[phase]
            if update(self.rule, b, 4 * b) != self.background[(phase + 1) % p]:
                return False
        # Write r=|x|+|y| and v=n-r. For r or v above bound, subtract
        # periods independently until in (bound-p,bound]. This preserves the
        # lookup keys for the target and its four inputs, axis type, and n>=t.
        # v<-1 uses only uniform backgrounds, already checked above.
        bound = t + d + 2*p + 6
        for r, v in product(range(bound+1), range(-1, bound+1)):
            n = r + v
            if n < t:
                continue
            inward = (0,) if r == 0 else (1,) if r == 1 else (1, 2)
            outer = self.shell(n, r + 1)
            inner = self.shell(n, r - 1) if r else 0
            for count in inward:
                neighbors = count*inner + (4-count)*outer
                if update(self.rule, self.shell(n, r), neighbors) != self.shell(n+1, r):
                    return False
        return True

    def diag(self, n, d):
        if n < self.start:
            return actual(self.rule, n).bit(d, d)
        return self.shell(n, 2*d)

    def population(self, n):
        if n < self.start:
            return actual(self.rule, n).population(n)
        # Outside the diamond, but inside the observed (2n+1)-square.
        outside = 2*n*(n+1)*self.background[n % self.period]
        return outside + self.shell(n,0) + sum(4*r*self.shell(n,r) for r in range(1,n+1))


def radial_candidate(rule, start, p, depth):
    # Learning uses only the axis. validate() checks the entire plane.
    bound = start + depth + 2*p + 6
    pattern, background = {}, {}
    trial = Radial(rule, start, p, depth, pattern, background)
    for n in range(start, 2*bound + 2):
        s = actual(rule,n)
        if background.setdefault(n % p, s.background) != s.background:
            return None
        for r in range(n+1):
            bit = s.bit(r,0)
            if pattern.setdefault(trial.key(n,r),bit) != bit:
                return None
    return trial if trial.validate() else None


class Arms:
    """The induction for the two growing-arm rules is in growing-arms.txt."""
    start, period, depth = 6, 2, 2

    def __init__(self, rule):
        assert rule in (245,501)
        self.rule = rule

    def diag(self,n,d):
        if n < 6:
            return actual(self.rule,n).bit(d,d)
        return int(d <= 1) ^ (n % 2)

    def population(self,n):
        if n < 6:
            return actual(self.rule,n).population(n)
        return 6*n-11 if n % 2 == 0 else (2*n+1)**2-(2*n+3)


class Frontier:
    """Prove the entire diagonal by survival and propagation of the front."""
    start, period, depth = 0, 2, 1

    def __init__(self, rule):
        self.rule = rule
        assert update(rule,0,0) == 0
        assert all(update(rule,0,k) for k in (1,2))
        assert all(update(rule,1,k) for k in (0,2,4))

    def diag(self,n,d):
        return int(2*d <= n)


class Paired:
    """Rule 785 has a parity invariant, proved in diagonal-parity.txt."""
    start, period, depth = 5, 2, 1

    def __init__(self, rule):
        self.rule = rule

    def diag(self,n,d):
        if n < 5:
            return actual(self.rule,n).bit(d,d)
        return int(n % 2 == 1 or 2*d > n)


@cache
def certify(rule):
    seen = {}
    for t in range(15):
        state = actual(rule,t)
        if state in seen:
            return Cycle(rule, seen[state], t-seen[state])
        seen[state] = t
    if rule in (245,501):
        return Arms(rule)
    if rule == 785:
        return Paired(rule)
    square_parameters = {43:(4,2,1),65:(6,1,2),107:(8,2,4),323:(6,1,2)}
    if rule in square_parameters:
        from square import probe
        model = probe(rule,*square_parameters[rule],1,actual,update)
        assert model is not None
        return model
    for p in (1,2,4):
        for start,depth in ((4,0),(5,1),(6,3),(8,5)):
            result = radial_candidate(rule,start,p,depth)
            if result:
                return result
    if update(rule,0,0) == 0 and all(update(rule,0,k) for k in (1,2)) and all(update(rule,1,k) for k in (0,2,4)):
        return Frontier(rule)
    return None
