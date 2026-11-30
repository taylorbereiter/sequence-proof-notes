"""Exact finite Sturm certificates for Bala's A206622. Python standard library."""

from math import isqrt
import sys


def certificate(p, h):
    assert p >= 5 and all(p % d for d in range(2, isqrt(p) + 1)) and h > 0
    modulus = p**h
    phi = (p - 1) * (modulus // p)
    weight = 2 * (4 + 2 * (phi - 1))
    index = 3 * (modulus + modulus // p)
    bound = weight * index // 12
    degree = modulus * bound
    # For every unit n the logarithmic coefficient is
    # 2/n * (sigma_3(n) - sigma_3(n/2)), omitting nonintegral arguments.
    sigma = [0] * (degree + 1)
    for d in range(1, degree + 1):
        cube = pow(d, 3, modulus)
        if cube:
            for k in range(d, degree + 1, d):
                sigma[k] += cube
    inv = {n: pow(n, -1, modulus) for n in range(1, modulus) if n % p}
    coeff = [0] * (degree + 1)
    for n in range(1, degree + 1):
        if n % p:
            half = 0 if n % 2 else sigma[n // 2]
            coeff[n] = 2 * (sigma[n] - half) * inv[n % modulus] % modulus
    # Kronecker substitution in base 256^width. Every convolution digit is
    # less than that base because at most degree+1 products contribute.
    width = max(1, (((degree + 1) * (modulus - 1)**2).bit_length() + 7) // 8)
    packed = int.from_bytes(b''.join(x.to_bytes(width, 'little') for x in coeff), 'little')
    square = (packed * packed).to_bytes((2 * degree + 1) * width, 'little')
    for j in range(1, bound + 1):
        n = j * modulus
        value = int.from_bytes(square[n * width:(n + 1) * width], 'little')
        if n <= 2000:
            assert value == sum(coeff[i] * coeff[n - i] for i in range(1, n))
        assert value % modulus == 0, (p, h, j, value % modulus)
    print(f'p={p}, h={h}, Sturm bound={bound}, degree={degree}: all pass', flush=True)


if __name__ == '__main__':
    cases = [(5, 1), (5, 2), (7, 1), (7, 2), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1), (29, 1), (31, 1)]
    if len(sys.argv) == 1:
        cases.extend([(5, 3), (11, 2), (13, 2)])
    elif len(sys.argv) == 3:
        cases = [(int(sys.argv[1]), int(sys.argv[2]))]
    elif sys.argv[1:] != ['--quick']:
        raise SystemExit('Usage: check_a206622_sturm.py [--quick | prime depth]')
    for prime, depth in cases:
        certificate(prime, depth)
