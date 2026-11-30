"""Exact order, tie and parity checks for symmetric lattice disk constructions."""
from fractions import Fraction
from itertools import groupby


def squared_distance(p, u):
    return (p[0]-u[0])**2+(p[1]-u[1])**2


def check_disk_reflections(u, transform, axis_spacing_squared, has_axis_sites):
    bound = 15
    points = {(x, y) for x in range(-bound-2, bound+3)
              for y in range(-bound-2, bound+3)
              if squared_distance((x,y),u) <= bound*bound}
    ordered = sorted(points, key=lambda p: squared_distance(p,u))
    filled = set()
    last_singleton = None
    skipped = checked = 0
    for radius_squared, group in groupby(ordered, key=lambda p: squared_distance(p,u)):
        shell = set(group)
        seed = min(shell)
        assert shell == {seed, transform(seed)}
        assert len(shell) in (1,2)
        if len(shell) == 2 and has_axis_sites and last_singleton is not None:
            target = len(filled)+1
            adjusted = filled.union(shell)-{last_singleton}
            assert len(adjusted)==target and {transform(p) for p in adjusted}==adjusted
            inner = squared_distance(last_singleton,u)
            # Exact test sqrt(radius_squared)-sqrt(inner) <= sqrt(axis_spacing_squared).
            difference = radius_squared-inner-axis_spacing_squared
            assert difference <= 0 or difference**2 <= 4*inner*axis_spacing_squared
            assert (filled|shell)-adjusted == {last_singleton}
            skipped += 1
        filled.update(shell)
        assert {transform(p) for p in filled} == filled
        if len(shell) == 1:
            assert transform(seed)==seed and has_axis_sites
            last_singleton=seed
        if not has_axis_sites:
            assert len(filled) == 2*(checked+1)
        checked += 1
    return checked, skipped


def check_disk_half_turns():
    total = shells = 0
    for a,b in [(0,0),(1,0),(0,1),(1,1)]:
        transform = lambda p:(a-p[0], b-p[1])
        u=Fraction(a,2), Fraction(b,2)
        points = {(x,y) for x in range(-14,16) for y in range(-14,16)
                  if squared_distance((x,y),u)<=13**2}
        ordered=sorted(points,key=lambda p:squared_distance(p,u))
        filled = set()
        cardinalities = set()
        for _, group in groupby(ordered,key=lambda p:squared_distance(p,u)):
            shell = set(group)
            pairs = [(p,transform(p)) for p in sorted(shell) if p<transform(p)]
            fixed = {p for p in shell if p==transform(p)}
            assert shell==fixed.union(p for pair in pairs for p in pair)
            if fixed:
                assert fixed=={(0,0)} and not filled and (a,b)==(0,0)
                filled.update(fixed)
                cardinalities.add(1)
            for left,right in pairs:
                filled.update((left,right))
                assert {transform(p) for p in filled}==filled
                cardinalities.add(len(filled))
            shells += 1
        first = 1 if (a,b)==(0,0) else 2
        assert cardinalities==set(range(first,len(points)+1,2))
        total += len(cardinalities)
    return shells,total


def main():
    # Denominator exceeds all coordinate sums/differences in the test, giving
    # no accidental equal-radius orbit pairs in these finite windows.
    t=Fraction(237,1013)
    cases = [
        ((t,Fraction(0)), lambda p:(p[0],-p[1]), 1, True),
        ((t,t), lambda p:(p[1],p[0]), 2, True),
        ((t,Fraction(1,2)), lambda p:(p[0],1-p[1]), 1, False),
    ]
    checks=[check_disk_reflections(*case) for case in cases]
    assert all(checks[j][1]>100 for j in (0,1)) and checks[2][1]==0
    shells, sizes=check_disk_half_turns()
    print("Reflection shells and skipped sizes repaired by one axis-site omission:", checks)
    print(f"Half-turn shells checked: {shells}; admissible cardinalities realized: {sizes}.")


if __name__=="__main__":
    main()
