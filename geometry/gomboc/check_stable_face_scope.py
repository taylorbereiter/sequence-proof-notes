"""Verify the two additional poles of the downloaded stable-face exchange archive."""

from argparse import ArgumentParser
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('extracted_archive', type=Path)
    folder = parser.parse_args().extracted_archive
    spec = spec_from_file_location('all_pairs_verify', folder / 'all_pairs_verify.py')
    geom = module_from_spec(spec)
    spec.loader.exec_module(geom)
    cases = [
        (274, ['29/160', '29/32', '61/160'], [0, 47, 55, 70],
         'cc8a0ad1d786d679e9a00ba78bdebc160fcc8d8274ea1844b7ed3e681e03a5e6'),
        (277, ['21/80', '71/80', '29/80'], [0, 46, 54, 69, 95],
         '83b7c7c51fd08313129cd13cc36b88fb208bca2f087306e5043886ccb9a525b3')
    ]
    for edges, coordinates, stable, digest in cases:
        path = folder / 'solids' / f'{edges}.json'
        rows = json.loads(path.read_bytes())['planes']
        pole = list(map(Fraction, coordinates))
        slacks = [row[3] - geom.dot(row, pole) for row in rows]
        assert min(slacks) > 0
        squared = [gap**2 / geom.dot(row, row) for gap, row in zip(slacks, rows)]
        assert all(squared[0] < other for other in squared[1:])
        centroid = geom.centroid
        try:
            geom.centroid = lambda _: pole
            audit = geom.certificate(path)
        finally:
            geom.centroid = centroid
        assert audit['input_sha256'] == digest and audit['stable_facets'] == stable
        assert audit['counts']['E'] == edges and audit['counts']['U'] == 1
        assert audit['counts']['S'] == len(stable) and audit['counts']['H'] == len(stable) - 1
        print(edges, coordinates, audit['counts'], 'unique closest face 0', flush=True)


if __name__ == '__main__':
    main()
