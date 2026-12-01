"""Enclose the concentric radius ratio about the exact uniform volume centroid."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import sys

from all_pairs_verify import centroid, dot, ridges


def measure(path):
    planes = json.loads(path.read_bytes())['planes']
    vertices, _, cycles = ridges(planes)
    center = centroid(cycles)
    distances = []
    for row in planes:
        gap = row[3] - dot(row, center)
        assert gap > 0
        distances.append(gap**2 / dot(row, row))
    outer_squared = max(sum((Fraction(v[i], v[3]) - center[i])**2 for i in range(3))
                        for v in vertices)
    ratio_squared = outer_squared / min(distances)
    scale = 10**6
    lower = isqrt(ratio_squared.numerator*scale**2 // ratio_squared.denominator)
    return lower, lower+1, scale


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    low, high, scale = measure(Path(sys.argv[1]))
    print(f"Centered radius ratio in [{low}/{scale}, {high}/{scale}).")
