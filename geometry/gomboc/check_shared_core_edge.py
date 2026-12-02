"""Verify a shared forbidden pair of farthest corners under every positive metric."""
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import json,sys

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def det(a,b,c):return sum(a[k]*(b[(k+1)%3]*c[(k+2)%3]-b[(k+2)%3]*c[(k+1)%3]) for k in range(3))

def main(path):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()=='1aed97eba686d572c1288ea2fd7e1bad49a0c23cd04a0069e192fe5a207f8e01'
    with ZipFile(BytesIO(raw)) as z:
        fixture=json.loads(z.read('marked-cores.json'))['shared_physical_fixture']
        with ZipFile(BytesIO(z.read('gomboc-chain-chart-atlas.zip'))) as a:
            with ZipFile(BytesIO(a.read('optimal-volume-templates.zip'))) as b:
                maps=json.loads(b.read('e17dual_setup.json'))['maps']
    assert fixture['seed']==57
    first={57,62,382,391,393,418,422,426,455,460}
    edge_sets=[];norms=[[],[]];positive_matrices=[]
    seen=[]
    for record in fixture['realizations']:
        layout=record['layout'];seen.append(layout)
        p=[tuple(map(Q,pt)) for pt in fixture['core']+record['endpoints']]
        perm=record['core_labels']+record['tips'];assert sorted(perm)==list(range(10))
        fs=[[perm.index(k) for k in f] for f in maps[layout]]
        ed={tuple(sorted((i,j))) for f in fs for i,j in zip(f,f[1:]+f[:1])}
        assert len(ed)==17 and (5,7) in ed
        edge_sets.append(ed)
        m=0;moment=[0,0,0];origin=p[0]
        for f in fs:
            if 0 in f:continue
            for j in range(1,len(f)-1):
                tet=[origin,p[f[0]],p[f[j]],p[f[j+1]]]
                mass=abs(det(*(sub(v,origin) for v in tet[1:])))
                assert mass>0
                m+=mass
                for k in range(3):moment[k]+=mass*sum(v[k] for v in tet)
        x=[sub(v,[k/(4*m) for k in moment]) for v in p]
        if layout in first:tip,span,weights=5,(1,2,8),(47,28,25)
        else:
            assert layout in (166,173)
            tip,span,weights=7,(0,3,8),(43,41,16)
        assert not {5,7}.intersection(span)
        basis=[x[i] for i in span];div=det(*basis);assert div
        coeff=[det(*(x[tip] if j==k else basis[j] for j in range(3)))/div for k in range(3)]
        assert all(x[tip][k]==sum(v*p[k] for v,p in zip(coeff,basis)) for k in range(3))
        L=sum(map(abs,coeff));assert L<1
        norms[layout not in first].append(L)
        # Optional common constant coefficients: diag(weights/100)-c c^T
        # is positive definite precisely when sum(100 c_i^2 / weights_i)<1.
        if sum(100*c*c/w for c,w in zip(coeff,weights))<1:positive_matrices.append(layout)
    assert sorted(seen)==[57,62,166,173,173,382,391,393,418,422,426,455,460]
    assert list(map(max,norms))==[Q(3212469246600833671,3758891143097987050),Q(795704166267,987199886101)]
    union=set.union(*edge_sets)
    assert len(union)==20 and len(set.intersection(*edge_sets))==14
    assert not any(tuple(sorted((5,j))) in union for j in (1,2,8))
    assert not any(tuple(sorted((7,j))) in union for j in (0,3,8))
    assert sorted(positive_matrices)==[57,62,166,173,173,382,418,422,455,460]
    print('PASS edge 5-7 cannot have the two greatest centroidal radii under any positive metric on all 13 fixed placements, 12 distinct layouts.')
    print('Maximal coefficient sums',*[str(max(z)) for z in norms])
    print('Common fixed positive-definite matrix weights also pass in',len(positive_matrices),'placements.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    main(Path(sys.argv[1]))
