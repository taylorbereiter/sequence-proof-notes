"""Count possible top edges directly from physical facet cycles and pinned exact sources."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import gzip
import json


BASE='gomboc-upright-joint-census.zip'
WALL='gomboc-five-roof-highest-wall.zip'
HEIGHT='gomboc-five-roof-height-interval.zip'
PARALLEL='gomboc-seventeen-edge-no-parallel-rest.zip'
PINS={BASE:'9bcfd911bd67c8f3bf6e0da251c599687de8c2dc5f6b51fc187a582bb934a98d',
      WALL:'c88977a8cf2ef30de94eca2475d028148bd1fb2c4af44910b19ff1a47c0f517c',
      HEIGHT:'6034a137ed507e1c04facc2685796f6ec00b44833a566bec84d797e7e656d55a',
      PARALLEL:'be44efd7db3f9c70ab6ae69293008de8965c2defb84e0171feaf85487f1d0e27'}
PARENTS=(-1,0,1,2,3,4,5,4,0)


def member(z,n):
    data=z.read(n)
    return json.loads(gzip.decompress(data) if n.endswith('.gz') else data)


def canonical(forest,root):
    def visit(v,parent):
        children=sorted(visit(w,v) for w in forest[v] if w!=parent)
        return ('('+''.join(word for word,order in children)+')',
                (v,)+tuple(x for word,order in children for x in order))
    return visit(root,-1)


def geometry(faces,order,allowed):
    # Use only consecutive corners on the true cycle of canonical wall 6.
    walls=[set(faces[i]) for i in order]
    top_cycle=faces[order[6]]
    before=0
    sites=[]
    for u,v in zip(top_cycle,top_cycle[1:]+top_cycle[:1]):
        if u in walls[0] or v in walls[0]:continue
        before+=1
        at_u={i for i,wall in enumerate(walls) if u in wall}
        at_v={i for i,wall in enumerate(walls) if v in wall}
        shared=at_u&at_v
        assert len(shared)==2 and 6 in shared
        partner,=shared-{6}
        ends=[q-shared for q in (at_u,at_v)]
        assert all(ends) and not (ends[0]&ends[1])
        if all(frozenset((6,partner,k)) in allowed for third_walls in ends for k in third_walls):
            assert partner in (2,3,4,5,7)
            if partner in (2,3,4):assert {tuple(sorted(q)) for q in ends}=={(5,),(7,)}
            assert len(at_u)+len(at_v)<=8
            sites.append((u,v,partner))
    return before,sites


def check(directory):
    for n,s in PINS.items():assert sha256((directory/n).read_bytes()).hexdigest()==s
    with ZipFile(directory/BASE) as z:
        atlas=member(z,'atlas.json');baseline=member(z,'remaining.json.gz')
    with ZipFile(directory/WALL) as z:removed=member(z,'excluded.json.gz')
    with ZipFile(directory/HEIGHT) as z:
        interval=member(z,'summary.json');transfer=member(z,'transfer.json')
    cap={frozenset(map(int,s)):Fraction(a) for s,a in interval['triangle_endpoints'].items()}
    bounds=[Fraction(3),Fraction(57,20)]
    menus=[{tri for tri,a in cap.items() if a<b} for b in bounds]
    assert len(menus[0])==7 and len(menus[1])==5
    assert {''.join(map(str,sorted(t))) for t in menus[0]}==set(transfer['maximal_contact_menus'][0])
    assert transfer['baseline']==transfer['remaining']==70543 and transfer['removed']==0
    target=[[] for _ in PARENTS]
    for v,p in enumerate(PARENTS[1:],1):target[v].append(p);target[p].append(v)
    target_word=canonical(target,0)[0]
    total=marked=before_sites=0
    counted=[Counter() for _ in menus]
    partners=[Counter() for _ in menus]
    for m,rows in baseline.items():
        faces=atlas[int(m)]
        # Preserve the atlas ordering of the 17 physical edges used by the stored mask.
        edge_order=dict.fromkeys(tuple(sorted((u,v))) for f in faces for u,v in zip(f,f[1:]+f[:1]))
        dual_pairs=[tuple(i for i,f in enumerate(faces) if u in f and v in f) for u,v in edge_order]
        assert len(dual_pairs)==17 and all(len(p)==2 for p in dual_pairs)
        gone={(t,r):w for t,r,w in removed.get(m,[])}
        for t,r,bits in rows:
            excluded=gone.get((t,r),0);assert excluded&bits==excluded
            bits^=excluded;total+=bits.bit_count()
            if not bits:continue
            tree=[[] for _ in faces]
            for k,(a,b) in enumerate(dual_pairs):
                if not t&(1<<k):tree[a].append(b);tree[b].append(a)
            for base in range(9):
                if not bits&(1<<base):continue
                word,order=canonical(tree,base)
                if word!=target_word:continue
                marked+=1
                results=[geometry(faces,order,allowed) for allowed in menus]
                before_sites+=results[0][0]
                for k,(count,sites) in enumerate(results):
                    assert count==results[0][0]
                    counted[k][len(sites)]+=1
                    partners[k].update(j for u,v,j in sites)
    assert (total,marked,before_sites)==(70543,8953,22657)
    assert sum(partners[0].values())==6994 and counted[0][0]==4154
    assert partners[0]=={2:139,3:88,4:696,5:2545,7:3526}
    assert sum(partners[1].values())==3425 and counted[1][0]==6213
    assert partners[1]=={3:88,4:696,5:998,7:1643}
    print('Input marks',total,'five-wall marks',marked,'eligible wall-6 edge sites',before_sites)
    for b,counts,by_wall in zip(bounds,counted,partners):
        print('Support ratio at most',b,': edge sites',sum(by_wall.values()),'marks with zero edge sites',counts[0],
              'partner counts',dict(sorted(by_wall.items())),'edge counts per mark',dict(sorted(counts.items())))


if __name__=='__main__':
    assert __debug__
    parser=ArgumentParser();parser.add_argument('archives',type=Path);check(parser.parse_args().archives)
