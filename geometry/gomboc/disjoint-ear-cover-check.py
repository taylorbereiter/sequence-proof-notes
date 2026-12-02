"""Check the cover and its linear-programming dual using only standard Python."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import sys


def verify(source, receipt):
    if source.suffix == '.zip':
        with ZipFile(source) as archive:
            raw = archive.read('marked-cores.json')
    else:
        raw = source.read_bytes()
    cert = json.loads(receipt.read_bytes())
    assert sha256(raw).hexdigest() == cert['source_sha256']
    classes = [set(row['layouts']) for row in json.loads(raw)['classes']]
    universe = set.union(*classes)
    assert len(classes) == 609 and len(universe) == 549
    chosen = cert['cover']
    assert len(chosen) == len(set(chosen)) and all(0 <= k < 609 for k in chosen)
    assert set.union(*(classes[k] for k in chosen)) == universe
    weights = {int(i): Fraction(q) for i, q in cert['dual_weights'].items()}
    assert weights.keys() <= universe and all(q > 0 for q in weights.values())
    for group in classes:
        assert sum(weights.get(i, 0) for i in group) <= 1
    total = sum(weights.values())
    low = -(-total.numerator // total.denominator)
    assert (low, len(chosen)) == (cert['lower'], cert['upper']) == (124, 128)
    print(f'PASS {len(chosen)} classes cover {len(universe)} layouts.')
    print(f'PASS all {len(classes)} dual inequalities; weight {total} on {len(weights)} layouts; at least {low} classes required.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions for exact verification.')
    base = Path(__file__).resolve().parent
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('gomboc-disjoint-ear-products.zip')
    verify(source, base/'disjoint-ear-cover-benchmark.json')
