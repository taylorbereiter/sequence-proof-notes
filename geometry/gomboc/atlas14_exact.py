"""Exhaust all seven-vertex, fourteen-edge candidates, using only integer sets.

Every discarded labeled graph either has degree below three, has a separating
pair, or contains a directly checked K5 or K3,3 minor. Output face lists can
be used to reconstruct the nine-vertex duals. The eight proposed embeddings
are input data; the covering test does not require any graph database.
"""
from itertools import combinations, permutations
import json
from pathlib import Path

n=7
pairs=list(combinations(range(n),2))
pidx={p:i for i,p in enumerate(pairs)}
perms=[tuple(pidx[tuple(sorted((p[i],p[j])))] for i,j in pairs) for p in permutations(range(n))]


def mask(edges):
    return sum(1<<pidx[tuple(sorted(e))] for e in edges)


def connected(vertices,ed):
    reached={min(vertices)}
    while True:
        nxt=reached|{y for x in reached for y in vertices if (min(x,y),max(x,y)) in ed}
        if reached==nxt:return nxt==set(vertices)
        reached=nxt


def has_minor(ed):
    # Enumerate up to two contractions and optional vertex deletions by simply
    # testing subgraphs. Only a positive witness is used to discard a graph.
    stack=[(tuple(range(7)),ed)]
    while stack:
        verts,edges=stack.pop()
        def linked(i,j):return (min(i,j),max(i,j)) in edges
        if any(all(linked(i,j) for i,j in combinations(s,2)) for s in combinations(verts,5)):return True
        for six in combinations(verts,6):
            for side in combinations(six,3):
                if all(linked(i,j) for i in side for j in six if j not in side):return True
        if len(verts)>5:
            for a,b in edges:
                nxt=tuple(x for x in verts if x!=b)
                compressed={tuple(sorted((a if x==b else x,a if y==b else y))) for x,y in edges if (x,y)!=(a,b)}
                stack.append((nxt,compressed))
    return False


def embedding(faces):
    edges={}
    for i,cycle in enumerate(faces):
        assert len(cycle)>=3 and len(set(cycle))==len(cycle)
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):edges.setdefault((a,b),[]).append(i)
    assert all(len(h)==1 and (b,a) in edges for (a,b),h in edges.items())
    primal={tuple(sorted(k)) for k in edges}
    assert len(primal)==14 and len(faces)==9
    for v in range(n):
        link={}
        for f in faces:
            if v in f:
                j=f.index(v);link[f[j-1]]=f[(j+1)%len(f)]
        x=next(iter(link));seen=set()
        while x not in seen:seen.add(x);x=link[x]
        assert seen==set(link) and len(seen)>=3
    # A connected closed orientable surface with Euler characteristic 2 is
    # the sphere. Each supplied map gives a planar embedding of its graph.
    assert connected(range(n),primal)
    return primal


def relabels(ed):
    idx=[pidx[e] for e in ed]
    return {sum(1<<p[i] for i in idx) for p in perms}


def run(file):
    accepted=set(); known_bad=set()
    graphs=json.loads(Path(file).read_text())
    for t in graphs:
        ed=embedding(t['faces'])
        assert all(connected(set(range(n))-set(z),ed) for z in combinations(range(n),2))
        orbit=relabels(ed);assert not (accepted & orbit);accepted.update(orbit)
    counts={'low_degree':0,'planar':0,'other':0}; rejected_classes=0
    for absent in combinations(range(len(pairs)),7):
        missing=[pairs[k] for k in absent]
        deg=[0]*n
        for x,y in missing:deg[x]+=1;deg[y]+=1
        if max(deg)>3:counts['low_degree']+=1;continue
        code=(1<<21)-1-sum(1<<j for j in absent)
        if code in accepted:counts['planar']+=1;continue
        if code not in known_bad:
            edges=set(pairs)-set(missing)
            cut=any(not connected(set(range(n))-set(z),edges) for z in combinations(range(n),2))
            assert cut or has_minor(edges),'Unaccounted-for graph'
            known_bad.update(relabels(edges));rejected_classes+=1
        counts['other']+=1
    assert sum(counts.values())==116280 and counts['planar']==len(accepted)
    print('PASS',len(graphs),'sphere embeddings up to relabeling;',counts,'other classes',rejected_classes)


if __name__=='__main__':
    import sys
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    run(sys.argv[1])
