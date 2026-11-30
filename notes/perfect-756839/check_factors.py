"""Verify the proper divisors of (2**756839-1)*2**j-1 in the binary certificate.

Run python check_factors.py factors.bin.zlib. Supply additional sieve text files
to rebuild the certificate, retaining the smallest reported divisor per exponent.
"""

import argparse
import hashlib
import struct
import zlib
from pathlib import Path


P = 756839
EXPONENTS = (2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279,
             2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213, 19937, 21701,
             23209, 44497, 86243, 110503, 132049, 216091)


def admissible_odd_exponents():
    sums = 1
    for e in EXPONENTS:
        sums |= sums << e
    assert sums.bit_count() == 704049
    bits = sums.to_bytes((sums.bit_length() + 7) // 8, 'little')
    possible = []
    for j in range(1, P, 2):
        s = P - 1 - j
        if s // 8 < len(bits) and (bits[s // 8] >> (s % 8)) & 1:
            possible.append(j)
    assert len(possible) == 352023
    return possible


def pack(certificate, files, possible):
    factors = dict.fromkeys(possible, 0)
    for path in files:
        with path.open() as source:
            for line in source:
                if not line.startswith('#'):
                    j, q = map(int, line.split())
                    if not factors[j] or q < factors[j]:
                        factors[j] = q
    raw = b''.join(struct.pack('<I', factors[j]) for j in possible)
    certificate.write_bytes(zlib.compress(raw, level=9))


def check(certificate, possible):
    data = certificate.read_bytes()
    raw = zlib.decompress(data)
    assert len(raw) == 4 * len(possible)
    bounds = (100, 10000, 1000000, 5000000, 100000000, 1000000000, 2**32 - 1)
    remaining = [len(possible)] * len(bounds)
    mersenne_residues = {}
    survivors = []
    for j, (q,) in zip(possible, struct.iter_unpack('<I', raw)):
        if q == 0:
            survivors.append(j)
            continue
        # Every q is far smaller than 2**P-1. Its primality is unnecessary.
        assert q >= 3 and q % 2 == 1
        if q not in mersenne_residues:
            mersenne_residues[q] = (pow(2, P, q) - 1) % q
        assert mersenne_residues[q] * pow(2, j, q) % q == 1, (j, q)
        for i, limit in enumerate(bounds):
            if q <= limit:
                remaining[i] -= 1
    for limit, count in zip(bounds, remaining):
        print(f'factor bound {limit:>10}: {count} remaining')
    print('least and greatest surviving exponents:', survivors[0], survivors[-1])
    print('checked proper divisors:', len(possible) - len(survivors))
    print('certificate SHA-256:', hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    parser.add_argument('sieve_outputs', nargs='*', type=Path)
    args = parser.parse_args()
    possible = admissible_odd_exponents()
    if args.sieve_outputs:
        pack(args.certificate, args.sieve_outputs, possible)
    check(args.certificate, possible)
