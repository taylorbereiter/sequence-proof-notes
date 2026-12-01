"""Replay the radius and edge-count restrictions from support-cap coverage."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import sys

from cap_tree_radius import make_trees, signature, tree_bounds
from check_sharp_cap_increment import increment_upper
from shadow_cap_area import SCALE, ceil_sqrt, certify


def parent_word(parents, node=0):
    return '(' + ''.join(sorted(parent_word(parents, i) for i,p in enumerate(parents,1)
                                if p == node)) + ')'


def check(prior):
    if sha256(prior.read_bytes()).hexdigest() != 'adcff9f004e47ca2d6ca8bb855825de56842219d1109662f71a2321f26f1288a':
        raise ValueError("Incorrect prerequisite archive")
    with ZipFile(prior) as packed:
        older = set(json.loads(packed.read('baseline.json'))['known_polar'])
        added = {parent_word(json.loads(packed.read(name))['tree']) for name in packed.namelist()
                 if name.startswith('ordinary-support-polar9/') and name.endswith('.json')}
    assert len(older)==244 and len(added)==9 and not (older & added)
    trees = make_trees(9)
    assert len(trees)==286 and len({signature(t) for t in trees})==286
    remaining=[t for t in trees if signature(t) not in (older|added)]
    assert len(remaining)==33
    results = tree_bounds(remaining, "4.5", 320, 80)
    worst = max(results.values())
    assert worst == Q(15949149197, 8000000000) and worst < 2
    print(f"All 33 polar trees fail sphere coverage at radius ratio <= 4.5; maximum {worst}")
    assert certify("3", 1024, 128)[0] >= 10
    kappa = Q("1.0446")
    count, coarse_delta = certify(kappa, 1024, 128)
    assert count >= 250
    delta = Q(7800955, 10**9)
    assert increment_upper(kappa) < delta < coarse_delta
    pi_lo = Q(333,106)
    eps = kappa - 1
    log_upper = eps - eps**2/2 + eps**3/3
    assert 2*113*log_upper < pi_lo**2
    # Assuming V<=338, enumerate all remaining possible lengths of the antipodal path.
    for n in range(114,339):
        root = 1 - 1/kappa
        sqrt_out = Q(ceil_sqrt(2*n*SCALE**2),SCALE)
        assert root + log_upper*sqrt_out/pi_lo + (338-n)*delta < 2
    print("At ratio <= 1.0446, V>=339 with a single unstable corner. By polarity E>=676 in the prize class.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(Path(sys.argv[1]))
