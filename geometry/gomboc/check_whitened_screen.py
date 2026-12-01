"""Compute the shape-specific covariance screen from exact integer halfspaces."""
import argparse
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json

from all_pairs_verify import centroid, cross, dot, ridges
from check_volume_covariance import enclose, moments


def quadratic(matrix, vector):
    return sum(vector[i] * dot(row, vector) for i, row in enumerate(matrix))


def sqrt_bracket(value, scale):
    lower = isqrt(value.numerator * scale * scale // value.denominator)
    return [lower, lower + 1, scale]


def screen(planes, scale=10**6):
    if any(len(row) != 4 or any(type(z) is not int for z in row) or row[3] <= 0 for row in planes):
        raise ValueError('Expected integer supporting planes with positive offsets')
    vertices, _, faces = ridges(planes)
    center = centroid(faces)
    covariance = moments(planes)
    cofactors = [cross(covariance[(i + 1) % 3], covariance[(i + 2) % 3]) for i in range(3)]
    determinant = dot(covariance[0], cofactors[0])
    if determinant <= 0:
        raise ValueError('Volume covariance must be positive definite')
    points = [[Fraction(v[k], v[3]) - center[k] for k in range(3)] for v in vertices]
    polar = [[a / (row[3] - dot(row, center)) for a in row[:3]] for row in planes]
    outer_squared = max(quadratic(cofactors, point) for point in points) / determinant
    inverse_inner_squared = max(quadratic(covariance, point) for point in polar)
    ratio_squared = outer_squared * inverse_inner_squared
    ratios = enclose(covariance, 90, scale)
    result = {'whitened_radius_ratio': sqrt_bracket(ratio_squared, scale), 'std_ratios': ratios}
    for label, name in [('one_stable', 'd2/d3'), ('one_unstable', 'd1/d2')]:
        lower, _, base = ratios[name]
        required = max(Fraction(1), Fraction(lower, base)**2 / ratio_squared)
        result['necessary_condition_number_' + label] = sqrt_bracket(required, scale)
    return result


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input', type=Path, nargs='+')
    args = cli.parse_args()
    for path in args.input:
        print(path.name, json.dumps(screen(json.loads(path.read_bytes())['planes'])), flush=True)
