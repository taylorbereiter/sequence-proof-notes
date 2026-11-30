"""Finite checks for the disk moment, center displacement and torus series."""
from collections import Counter
from fractions import Fraction
from math import cos, hypot, pi, sin, sqrt


def disk(radius, ux, uy, scale=8):
    return {(x, y) for x in range(-radius-2, radius+3)
            for y in range(-radius-2, radius+3)
            if (scale*x-ux)**2+(scale*y-uy)**2 <= (scale*radius)**2}


def enumerate_squares(points):
    # Form opposite vertices by intersecting perpendicular equal-length diagonals.
    diagonals = {}
    for p in points:
        for q in points:
            if p >= q:
                continue
            mid = p[0]+q[0], p[1]+q[1]
            vec = q[0]-p[0], q[1]-p[1]
            diagonals[mid, vec] = (p, q)
    squares = set()
    for (mid, (a, b)), pair in diagonals.items():
        mate = diagonals.get((mid, (-b, a))) or diagonals.get((mid, (b, -a)))
        if mate:
            squares.add(tuple(sorted((*pair, *mate))))
    return squares


def angle_halfcircle(p, q):
    return p[0]*q[0]+p[1]*q[1] > 0


def check_moving_disks():
    cases = shell_scores = checked_coefficients = 0
    max_score_error = max_pair_error = 0
    for radius in (4, 7, 10):
        base = disk(radius, 0, 0)
        nb = len(base)
        full = disk(radius+2, 0, 0)
        squares = enumerate_squares(full)
        counts = Counter()
        local_scores = Counter()
        two_scores = Counter()
        for square in squares:
            counts[sum(p in base for p in square)] += 1
            for a, p in enumerate(square):
                other = square[:a]+square[a+1:]
                if all(t in base for t in other):
                    local_scores[p] += 1
                for b in range(a+1, 4):
                    if all(t in base for j, t in enumerate(square) if j not in (a, b)):
                        two_scores[tuple(sorted((p, square[b])))] += 1
        assert 4*counts[4] == nb*(nb-1)-4*sum(x*x+y*y for x, y in base)
        for ux, uy in [(3, 1), (0, 4), (4, 4), (-3, 2), (1, -2)]:
            new = disk(radius, ux, uy)
            edits = sorted(new ^ base)
            sign = {p: 1 if p in new else -1 for p in edits}
            direct = sum(all(p in new for p in square) for square in squares)
            # Independent exact coefficient extraction after substituting
            # 1_base + t * (1_new-1_base) in each of the four vertex indicators.
            coeff = [0]*5
            for square in squares:
                poly = [1]
                for p in square:
                    nxt = [0]*(len(poly)+1)
                    for j, value in enumerate(poly):
                        nxt[j] += int(p in base)*value
                        nxt[j+1] += sign.get(p, 0)*value
                    poly = nxt
                for j, value in enumerate(poly):
                    coeff[j] += value
            assert coeff[0] == counts[4]
            assert coeff[1] == sum(s*local_scores[p] for p, s in sign.items())
            assert coeff[2] == sum(sign[p]*sign[q]*two_scores[p, q]
                                   for i, p in enumerate(edits) for q in edits[i+1:])
            assert sum(coeff) == direct
            # Record the actual finite remainder when threshold H replaces codegree.
            h_pair = sum(sign[p]*sign[q]*angle_halfcircle(p, q)
                         for i, p in enumerate(edits) for q in edits[i+1:])
            max_pair_error = max(max_pair_error, abs(coeff[2]-h_pair))
            for p in edits:
                x, y = p
                err = abs(2*local_scores[p] - (nb-1-2*(x*x+y*y)))
                max_score_error = max(max_score_error, err)
                shell_scores += 1
            n = len(new)
            radial = sum(Fraction((8*x-ux)**2+(8*y-uy)**2, 64) for x, y in new)
            # The cardinality and translation errors in the moment bridge can
            # be separated without the R^2 area approximation.
            linear = Fraction(nb-1, 2)*(n-nb)-sum(sign[p]*(p[0]**2+p[1]**2) for p in edits)
            center_term = sum(Fraction(2*(ux*x+uy*y), 8) for x,y in new)
            center_term -= Fraction(n*(ux*ux+uy*uy), 64)
            reference = Fraction(n*(n-1), 4)-radial
            assert reference == counts[4]+linear+center_term+Fraction((n-nb)**2+n-nb, 4)
            cases += 1
            checked_coefficients += 5
    print(f"Checked {cases} moved disks, {shell_scores} local scores and "
          f"{checked_coefficients} expansion coefficients.")
    print("Largest observed absolute centered-score and pair-kernel errors:",
          Fraction(max_score_error, 2), max_pair_error)


def check_torus():
    box = 3
    mesh = 2*box+1
    vectors = [(x, y, hypot(x,y)) for x in range(-box, box+1)
               for y in range(-box, box+1) if x or y]
    for t in (1., 5.375, 11.4, 16.125):
        coeff = [cos(2*pi*d*t-5*pi/4)/(pi*pi*d**2.5) for x,y,d in vectors]
        values = [sum(a*cos(2*pi*(x*j+y*k)/mesh)
                      for (x, y, d), a in zip(vectors, coeff))
                  for j in range(mesh) for k in range(mesh)]
        assert abs(sum(values)/len(values)) < 1e-12
        assert abs(sum(y*y for y in values)/len(values)-sum(a*a for a in coeff)) < 1e-12
        assert max(values) > 0 > min(values)
    # Two harmonics cannot vanish simultaneously. At each zero of the first
    # cosine the second has absolute value sqrt(1/2).
    for j in range(4):
        zero = 7*pi/4+j*pi
        assert abs(cos(zero-5*pi/4)) < 1e-13
        assert abs(abs(cos(2*zero-5*pi/4))-sqrt(.5)) < 1e-13
    print("Verified finite torus Fourier means, Parseval and the two harmonics.")


if __name__ == "__main__":
    check_moving_disks()
    check_torus()
