"""Check Figure 7 of Almádi--Dawson--Domokos--Regős, using integers only."""
from itertools import combinations
from math import gcd
import json


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def sub(u,v):
    return tuple(a-b for a,b in zip(u,v))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def verify():
    vertices=((0,0,0),(10000,0,0),(10000,2890,0),
              (11216,1008,0),(11216,968,280))
    center=(10790,643,84)
    x=[sub(v,center) for v in vertices]
    names='ABCDE'
    facets={}
    for a,b,c in combinations(x,3):
        n=cross(sub(b,a),sub(c,a))
        if n==(0,0,0):
            continue
        h=dot(n,a)
        slack=[h-dot(n,v) for v in x]
        if min(slack)<0<max(slack):
            continue
        if min(slack)<0:
            n=tuple(-z for z in n)
            h=-h
        assert h>0, 'The asserted center must be strictly inside.'
        div=gcd(*n,h)
        name=''.join(names[i] for i,s in enumerate(slack) if s==0)
        plane=tuple(z//div for z in n),h//div
        assert name not in facets or facets[name]==plane
        facets[name]=plane
    assert sorted(facets)==['ABCD','ABE','ACE','BDE','CDE']

    vertex_maxima={names[i]:max(dot(v,sub(w,v)) for w in x if w!=v)
                   for i,v in enumerate(x)}
    assert all(vertex_maxima.values())
    unstable=[v for v,g in vertex_maxima.items() if g<0]
    facet_minima={}
    for name,(n,h) in facets.items():
        # Foot h n/(n·n) lies strictly inside facet iff every other plane
        # has positive slack at that foot.
        facet_minima[name]=min(k*dot(n,n)-h*dot(m,n)
                              for other,(m,k) in facets.items() if other!=name)
    assert all(facet_minima.values())
    stable=[f for f,g in facet_minima.items() if g>0]
    assert stable==['BDE'] and unstable==['A']
    return {'vertices':5,'facets':5,'stable':stable,'unstable':unstable,
            'vertex_maxima':vertex_maxima,'facet_slack_numerators':facet_minima}


if __name__=='__main__':
    print(json.dumps(verify(),sort_keys=True,indent=2))
