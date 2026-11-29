"""Count Duchon paths and compute the first recursive iterate over the rationals."""
from fractions import Fraction


def duchon_numbers(last):
    counts = {}
    for east in range(3 * last + 1):
        for north in range(2 * east // 3 + 1):
            if (east, north) == (0, 0):
                counts[east, north] = 1
            else:
                counts[east, north] = (
                    counts.get((east - 1, north), 0)
                    + counts.get((east, north - 1), 0)
                )
    return [counts[3 * n, 2 * n] for n in range(last + 1)]


def first_iterate(index, paths):
    coefficients = [Fraction(1)]
    for j in range(1, index + 1):
        convolution = sum(paths[i] * coefficients[j - i] for i in range(1, j + 1))
        coefficients.append(index * convolution / j)
    return coefficients[-1]


if __name__ == "__main__":
    paths = duchon_numbers(7)
    assert paths == [1, 2, 23, 377, 7229, 151491, 3361598, 77635093]
    first, seventh = first_iterate(1, paths), first_iterate(7, paths)
    assert first == 2 and seventh == Fraction(4425312797, 20)
    residue = seventh.numerator * pow(seventh.denominator, -1, 7) % 7
    assert residue == 4
    print("Duchon path counts d_0 through d_7:", paths)
    print("v_1 =", first, "and v_7 =", seventh)
    print("Their residues modulo 7 are 2 and", residue)
