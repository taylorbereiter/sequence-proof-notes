"""Use the extracted perspective-checker and five-affine-family archives."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    args=argparse.ArgumentParser()
    args.add_argument('perspective_archive',type=Path)
    args.add_argument('five_affine_families_archive',type=Path)
    cfg=args.parse_args()
    tools=cfg.perspective_archive.resolve()
    models=cfg.five_affine_families_archive.resolve()
    sys.path.insert(0,str(tools))
    import projective_affine_neighborhood as bounds
    records=json.loads(Path(__file__).with_name('projective-higher-caps.json').read_bytes())
    with TemporaryDirectory() as folder:
        note=Path(folder)/'record.json'
        for record in records:
            model=models/'models'/record['source']
            proof=models/'certificates'/model.name
            assert bounds.run(model,proof,models,[Fraction(record['eta'])],None)==record
            note.write_text(json.dumps(record))
            subprocess.run([sys.executable,'-B',str(tools/'replay_projective_cap.py'),str(models),str(proof),str(model),str(note)],check=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
