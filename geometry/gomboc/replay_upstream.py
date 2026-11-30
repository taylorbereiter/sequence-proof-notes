"""Replay the upstream checker from a clean checkpoint directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('upstream',type=Path)
args=p.parse_args()
here=Path(__file__).resolve().parent
script=args.upstream.resolve()/'src'/'certify_gomboc.py'
expected='dd71bab2fd84a4052f6cf967ca58a602e7a53ae7ecf97461d390f46579929dd9'
# Git on Windows may check out tracked text with CRLF. Normalize line endings
# solely for the source identity check, while leaving the loaded script intact.
raw=script.read_bytes()
digests={hashlib.sha256(v).hexdigest() for v in (raw,raw.replace(b'\r\n',b'\n'),raw.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n'))}
if expected not in digests:
    raise ValueError('Upstream verifier source differs from the pinned version')
with tempfile.TemporaryDirectory() as dest:
    env=dict(os.environ,CERT_NPZ=str(here/'F4474.npz'),CERT_EXPECT='1,0,1',CERT_DIR=dest,
             OPENBLAS_NUM_THREADS='2',OMP_NUM_THREADS='2',MKL_NUM_THREADS='2',PYTHONIOENCODING='utf-8',PYTHONUTF8='1')
    for phase in ('oracle','p1','p2','p3','p4','p5','report'):
        subprocess.run([sys.executable,'-B',str(script),phase],env=env,check=True)
    report=json.loads((Path(dest)/'CERTIFICATE.json').read_text(encoding='utf-8'))
    counts=report['certified_complex']
    if ([report[k] for k in ('S','H','U')]!=[1,0,1] or
        [counts[k] for k in ('F','E','V')]!=[4474,13416,8944] or
        report['input_sha256']!='4f4aa19b11d52f36c21ec3197e74b3f30c1bacb4418c97bc89816d02836e18d8'):
        raise ValueError('Unexpected output')
    print('Verified the 4,474-face witness from a fresh checkpoint directory.')
