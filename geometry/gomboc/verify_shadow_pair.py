"""Construct the steepest outgoing vertex forest and audit its dual complement."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import json
from math import lcm
import numpy as np
from all_pairs_verify import centroid, dot, plane, ridges


def check(path):
    if path.suffix == '.json':
        planes = json.loads(path.read_text())['planes']
    else:
        with np.load(path, allow_pickle=False) as data:
            planes = [plane(row) for row in np.column_stack((data['normals'], data['offs']))]
    vs,edges,faces=ridges(planes)
    c=centroid(faces)
    den=lcm(*(x.denominator for x in c))
    center=[int(x*den) for x in c]
    # Common-denominator vertex offsets and polar heights.
    relative={v:tuple(den*v[k]-center[k]*v[3] for k in range(3)) for v in vs}
    heights=[den*f[3]-dot(center,f) for f in planes]
    best={};outgoing={}
    for edge in edges:
        a,b=edge
        for u,v in [(a,b),(b,a)]:
            d=[v[k]*u[3]-u[k]*v[3] for k in range(3)]
            slope=dot(relative[u],d)
            if slope<=0:
                continue
            norm=dot(d,d)
            if u not in best or slope*slope*best[u][1]>best[u][0]*norm:
                best[u]=(slope*slope,norm)
                outgoing[u]=edge
    used=set(outgoing.values())
    assert len(used)==len(outgoing)
    dual={};saddles=[]
    for e,(a,b) in edges.items():
        if e in used:
            continue
        signs=[dot(planes[i],planes[j])*heights[i]-dot(planes[i],planes[i])*heights[j]
               for i,j in ((a,b),(b,a))]
        if max(signs)<0:
            saddles.append(e)
            continue
        assert max(signs)>0 and min(signs)<0, 'Incidental zero dual comparisons require a generic perturbation.'
        f=a if signs[0]>0 else b
        assert f not in dual, 'Two complement edges assigned to the same face'
        dual[f]=e
    result={'F':len(faces),'E':len(edges),'V':len(vs),'S':len(faces)-len(dual),
            'H':len(saddles),'U':len(vs)-len(outgoing),
            'primal_forest_edges':len(used),'dual_forest_edges':len(dual)}
    assert len(used)+len(dual)+len(saddles)==len(edges)
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',type=Path)
    args=ap.parse_args()
    print(check(args.input))
