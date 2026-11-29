"""Reproduce the finite checks for the binary pigeonhole proof note.

Run with Python 3.10 or newer. Only the Python standard library is used.
The CNF assigns each pigeon a binary address. For every hole and pigeon pair,
one clause forbids both pigeons from occupying that hole.
"""

from collections import Counter
from dataclasses import dataclass
from functools import cache
from itertools import combinations, product
from random import Random


@dataclass(frozen=True)
class Clause:
    pigeons: tuple[int, int]
    hole: int
    literals: tuple[int, ...]  # Signed, one-based variable indices.


def pigeonhole_cnf(holes):
    if holes < 2 or holes & (holes - 1):
        raise ValueError("The number of holes must be a power of two, at least two.")
    width = holes.bit_length() - 1
    clauses = []
    for i, j in combinations(range(holes + 1), 2):
        for h in range(holes):
            literals = []
            for pigeon in (i, j):
                for bit in range(width):
                    index = 1 + pigeon * width + bit
                    literals.append(-index if h & (1 << bit) else index)
            clauses.append(Clause((i, j), h, tuple(literals)))
    return width, clauses


def false_pattern(literals):
    """Return the mask and bit pattern of the unique way to falsify the clause locally."""
    mask = sum(1 << (abs(literal) - 1) for literal in literals)
    values = sum(1 << (-literal - 1) for literal in literals if literal < 0)
    return mask, values


def check_sign_changes(holes, width, clauses):
    """Produce a satisfying assignment for every one-literal sign change."""
    patterns = [false_pattern(clause.literals) for clause in clauses]
    flips = 0
    for c, clause in enumerate(clauses):
        i, j = clause.pigeons
        other_holes = iter(h for h in range(holes) if h != clause.hole)
        addresses = [
            clause.hole if p in (i, j) else next(other_holes)
            for p in range(holes + 1)
        ]
        assignment = sum(h << (p * width) for p, h in enumerate(addresses))
        falsified = [a for a, (mask, values) in enumerate(patterns)
                     if assignment & mask == values]
        assert falsified == [c]
        for index in range(len(clause.literals)):
            modified = list(clause.literals)
            modified[index] *= -1
            mask, values = false_pattern(modified)
            assert assignment & mask != values
            flips += 1
    return flips


def rename(literals, permutation):
    return tuple(permutation[abs(x) - 1] if x > 0 else -permutation[-x - 1]
                 for x in literals)


def accepts_disguise(holes, formula, permutation):
    """The certificate gives the signed images of the template's variables."""
    if holes < 2 or holes & (holes - 1):
        return False
    # Check the dimensions before constructing a template from certificate data.
    if len(formula) != holes * holes * (holes + 1) // 2:
        return False
    variables = (holes + 1) * (holes.bit_length() - 1)
    if sorted(abs(x) for x in permutation) != list(range(1, variables + 1)):
        return False
    _, template = pigeonhole_cnf(holes)
    expected = Counter(tuple(sorted(rename(c.literals, permutation))) for c in template)
    return expected == Counter(tuple(sorted(c)) for c in formula)


def check_disguises(holes, width, clauses):
    for seed in range(3):
        random = Random(seed)
        permutation = list(range(1, 1 + (holes + 1) * width))
        random.shuffle(permutation)
        permutation = [x if random.randrange(2) else -x for x in permutation]
        disguised = [list(rename(c.literals, permutation)) for c in clauses]
        for clause in disguised:
            random.shuffle(clause)
        random.shuffle(disguised)
        assert accepts_disguise(holes, disguised, permutation)
        # A single sign flip is satisfiable by the transported collision assignment.
        disguised[0][0] *= -1
        assert not accepts_disguise(holes, disguised, permutation)


def optimal_tree(holes, width, clauses):
    variables = (holes + 1) * width
    patterns = [false_pattern(clause.literals) for clause in clauses]

    @cache
    def solve(known, ones):
        # A leaf must exhibit an original clause falsified by the partial assignment.
        for c, (mask, values) in enumerate(patterns):
            if known & mask == mask and ones & mask == values:
                return 1, -(c + 1)
        best = None
        for position in range(variables):
            bit = 1 << position
            if known & bit:
                continue
            left, _ = solve(known | bit, ones)
            right, _ = solve(known | bit, ones | bit)
            candidate = (left + right, position)
            if best is None or candidate < best:
                best = candidate
        assert best is not None, "A total assignment failed to expose a collision."
        return best

    optimum, _ = solve(0, 0)
    # Independently replay the optimal tree against the pigeon addresses. Check the
    # clause named at every leaf and reconcile the number of distinct leaves.
    reached = set()
    for addresses in product(range(holes), repeat=holes + 1):
        known = ones = 0
        while True:
            _, choice = solve(known, ones)
            if choice < 0:
                clause = clauses[-choice - 1]
                i, j = clause.pigeons
                assert addresses[i] == addresses[j] == clause.hole
                reached.add((known, ones))
                break
            pigeon, address_bit = divmod(choice, width)
            known |= 1 << choice
            if addresses[pigeon] & (1 << address_bit):
                ones |= 1 << choice
    assert len(reached) == optimum
    return optimum


def run():
    for holes in (2, 4, 8):
        width, clauses = pigeonhole_cnf(holes)
        flips = check_sign_changes(holes, width, clauses)
        check_disguises(holes, width, clauses)
        summary = f"{holes} holes: {len(clauses)} clauses, {flips} sign flips checked"
        if holes <= 4:
            leaves = optimal_tree(holes, width, clauses)
            assert 2 ** (holes // 2) <= leaves <= 2 ** (2 * holes - 2 + width)
            summary += f", {leaves} leaves in a smallest bit-query refutation tree"
        print(summary + ", 3 signed renamings and their sign-flip controls checked")


if __name__ == "__main__":
    run()
