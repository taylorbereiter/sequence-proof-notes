"""Run `lake env python PATH/check_primepower.py PATH/TO/oeis-a323653.lean`.

Accept a local copy of the pinned official statement and build both Lean modules
inside a temporary directory. No network calls or installations are performed.
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SOURCE_SHA256 = 'f2c0fd560b0fed42a03f192b36351dfc22d559cdcf044470e0006cf5df491cc6'


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    source = Path(sys.argv[1]).read_bytes().replace(b'\r\n', b'\n')
    if hashlib.sha256(source).hexdigest() != SOURCE_SHA256:
        raise SystemExit('Unexpected statement source. See the pinned URL in the research note.')
    proof = Path(__file__).with_name('PrimePowerAbundancy.lean').resolve()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        module = root / 'OMAStatements' / 'S_oeis_a323653.lean'
        module.parent.mkdir()
        module.write_bytes(source)
        env = os.environ.copy()
        env['LEAN_PATH'] = str(root) + os.pathsep + env.get('LEAN_PATH', '')
        subprocess.run(['lean', '-R', root, '-o', module.with_suffix('.olean'), module], env=env, check=True)
        subprocess.run(['lean', proof], env=env, check=True)


if __name__ == '__main__':
    main()
