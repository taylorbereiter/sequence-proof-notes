"""Rebuild the union of two independent exact December 3 exclusions."""
import gzip
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile


def rows(data):
    bank = json.loads(gzip.decompress(data))
    return {(int(m), t, r): mask for m, items in bank.items() for t, r, mask in items}


def archive(folder, name, expected):
    data = (folder / name).read_bytes()
    assert sha256(data).hexdigest() == expected, name
    return ZipFile(BytesIO(data))


def main(folder):
    assert __debug__
    with archive(folder, 'gomboc-shared-tetrahedra-atlas.zip',
                 'e2c6b06d9f5be10d3a481987eb2f85d6bab565d94ba900ff833b6d74f62319a5') as z:
        bank = rows(z.read('baseline.json.gz'))
        routes = {(m,t,r) for src in json.loads(z.read('manifest.json')).values()
                  for m,t,r,_ in src['routes']}
    with archive(folder, 'gomboc-nearest-polar-face.zip',
                 'bef20c18b09c539cc391664dafe00104c4b96d7ada08cd01e247ead94a2c63b9') as z:
        polar = rows(z.read('excluded.json.gz'))
    start = {q:free for q,mask in bank.items() if q[0]!=615 and q not in routes
             if (free:=mask & ~polar.get(q,0))}
    assert sum(w.bit_count() for w in start.values()) == 266837
    with archive(folder, 'gomboc-six-layout-equilibrium-batch.zip',
                 '588950f2a20a4420373d21df282288d8eac7e80300092a5aed40b32c26fd5c17') as z:
        direct = rows(z.read('excluded.json.gz'))
    with archive(folder, 'gomboc-physical-resting-face-atlas.zip',
                 '80917648ff0d97cf33db8e82f818ed64bcad6e3335436c89e5def9cd5925fe53') as z:
        physical = rows(z.read('excluded.json.gz'))
    for data, expected in ((direct,754),(physical,69310)):
        assert sum(w.bit_count() for w in data.values()) == expected
        assert all((w & start.get(q,0)) == w for q,w in data.items())
    left = {q:free for q,w in start.items() if (free:=w & ~(direct.get(q,0) | physical.get(q,0)))}
    closed = {q[0] for q in start} - {q[0] for q in left}
    total = sum(w.bit_count() for w in left.values())
    assert closed == {214,231,235,468} and total == 197026
    overlap = sum((w & physical.get(q,0)).bit_count() for q,w in direct.items())
    assert overlap == 253
    print('Complete layouts', sorted(closed), 'overlap', overlap,
          'remaining assignments', total, 'remaining layouts', len({q[0] for q in left}))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
