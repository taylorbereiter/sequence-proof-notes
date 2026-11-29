"""Check the generating functions against independent uncompressed walk enumeration."""

import sympy as sp


def literal_counts(root_row, max_length):
    root = (root_row, 0)
    used = {root}
    counts = [0] * (1 + max_length // 2)
    counts[0] = 1

    def search(row, column):
        for new in ((row - 1, column), (row + 1, column),
                    (row, column - 1), (row, column + 1)):
            new_row, new_column = new
            if not 0 <= new_row <= 2:
                continue
            if new == root:
                if len(used) >= 4:
                    counts[len(used) // 2] += 1
                continue
            if new in used:
                continue
            distance = abs(new_row - root_row) + abs(new_column)
            if len(used) + distance > max_length:
                continue
            used.add(new)
            search(*new)
            used.remove(new)

    search(*root)
    return counts


def check(root_row, max_length=20):
    x, z = sp.symbols("x z")
    D = (1 - 2*x) * (1 + x**2)
    a = z * (1 - x + x**2) / D
    b = x * (1+x) / D
    middle = root_row == 1
    expected = ([1, -4, 14, -24, 37, -36, 16, -12] if middle
                else [1, -4, 10, -14, 27, -18, 10, -6])
    numerator = sum(c * x**j for j, c in enumerate(expected))
    exterior_marks = 4*z*a + 2*x*b if middle else 2*z*a + 2*x*b
    interior_marks = (2*a**2 if middle else a**2 + b**2) + 4*z*a*b
    reconstructed = 1 + 2*x*(exterior_marks + x*interior_marks)
    assert sp.cancel((D**2*reconstructed - numerator).subs(x, z**2)) == 0
    series = sp.series(numerator / D**2, x, 0, 1 + max_length // 2).removeO()
    actual = literal_counts(root_row, max_length)
    assert actual == [series.coeff(x, n) for n in range(len(actual))]
    print(f"Root row {root_row}, coefficients through perimeter {max_length}: {actual}")


if __name__ == "__main__":
    check(1)
    check(0)
