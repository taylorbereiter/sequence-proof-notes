"""Recount finite strict and arbitrary-boundary circular maxima and witnesses.

Circumcenters are enumerated by exact integer determinants and sites on one
circle are recounted by integer bit boards and opposite diagonals. This
checker is designed for the cardinalities in disk-circumcenter-results.json.
Requires Python, NumPy and Numba. Project attribution: @taylorbereiter with
OpenAI Codex.
"""
from argparse import ArgumentParser
from functools import cmp_to_key
from itertools import combinations
from math import comb, gcd, isqrt
from pathlib import Path
import json
import time

import numpy as np
from numba import njit

SUPPORTED_SIZES = frozenset({
    452, 1221, 2004, 2037, 2144, 2145, 2153, 2161, 2407, 2626, 2774,
    2932, 3048, 3218, 3342,
})


@njit
def relevant_triples(ring, needed):
    seen = set()
    relevant = set()
    length = len(ring)
    allowed = np.zeros((length, length), dtype=np.bool_)
    for i in range(length):
        x, y, s = ring[i]
        for j in range(i+1, length):
            X, Y, S = ring[j]
            dx, dy, h = X-x, Y-y, S-s
            allowed[i, j] = min(0, dx, dx+dy) <= h <= max(0, dx, dx+dy)
    for i in range(length):
        x, y, s = ring[i]
        for j in range(i+1, length):
            if not allowed[i,j]:
                continue
            ax, ay, aa = ring[j]
            vx, vy, vs = ax-x, ay-y, aa-s
            for k in range(j+1, length):
                if not (allowed[i,k] and allowed[j,k]):
                    continue
                bx, by, bb = ring[k]
                wx, wy, ws = bx-x, by-y, bb-s
                d = 2*(vx*wy-vy*wx)
                u, v = vs*wy-vy*ws, vx*ws-vs*wx
                if d < 0:
                    d, u, v = -d, -u, -v
                if d == 0 or not (0 <= 2*v <= 2*u <= d):
                    continue
                common = gcd(d, gcd(u, v))
                d, u, v = d//common, u//common, v//common
                threshold = d*s-2*u*x-2*v*y
                circle = (u, v, d, threshold)
                if circle in seen:
                    continue
                seen.add(circle)
                low, tied = 0, 0
                for xx, yy, ss in ring:
                    z = d*ss-2*u*xx-2*v*yy
                    low += z < threshold
                    tied += z == threshold
                if low < needed < low+tied:
                    relevant.add(circle)
    return list(relevant)


def shells(n):
    bound = isqrt(n)+4
    pts = [(x,y,x*x+y*y) for x in range(-bound,bound+1)
           for y in range(-bound,bound+1)]
    threshold = sorted(s for x,y,s in pts)[n-1]
    assert (bound-2)**2 > threshold
    # Order-n radius changes by at most |u|. Its possible terminal sites
    # obey ||p|-sqrt(threshold)| <= 2|u| <= sqrt(2).
    inner, ring = set(), []
    for x,y,s in pts:
        far = s+threshold>2 and (s+threshold-2)**2 > 4*s*threshold
        if far:
            if s < threshold:
                inner.add((x,y))
        else:
            ring.append((x,y,s))
    return inner, ring


def bit_score(occupied, extent):
    # Row pitch exceeds twice the span, so no shifted row can wrap into an
    # occupied column of another row. Only forward directions are counted.
    stride = 4*extent+3
    bits = sum(1 << ((y+extent)*stride+x+extent) for x,y in occupied)
    score = 0
    for dx in range(1,2*extent+1):
        for dy in range(2*extent-dx+1):
            u, v = dx+stride*dy, -dy+stride*dx
            score += (bits & (bits>>u) & (bits>>v) & (bits>>(u+v))).bit_count()
    return score


def delta_patterns(core, shell):
    indexes = {p:j for j,p in enumerate(shell)}
    occupied = core | set(shell)
    patterns = {}
    for p in shell:
        x,y = p
        for a,b in occupied:
            if (a,b)==p:
                continue
            xx, yy = x+a+y-b, y+b+a-x
            if (xx % 2) or (yy % 2):
                continue
            c, d = xx//2, yy//2
            other = (x+a-c,y+b-d)
            if (c,d) not in occupied or other not in occupied:
                continue
            required = [indexes[q] for q in [p,(a,b),(c,d),other] if q in indexes]
            if indexes[p] != min(required):
                continue
            mask = sum(1<<i for i in required)
            patterns[mask] = patterns.get(mask,0)+1
    return patterns


def cyclic_shell(tied, u, v, d):
    def compare(p,q):
        a,b = d*p[0]-u, d*p[1]-v
        c,e = d*q[0]-u, d*q[1]-v
        ap, aq = b<0 or (b==0 and a<0), e<0 or (e==0 and c<0)
        if ap != aq:
            return int(ap)-int(aq)
        return (a*e-b*c<0)-(a*e-b*c>0)
    return sorted(tied,key=cmp_to_key(compare))


@njit
def paired_max(left_value, right_value, pair_weights, right_masks, bounds,
               lowbit, popcount, need):
    """Visit each feasible (left subset, right subset) exactly once."""
    nl, nr = pair_weights.shape
    nlo = nr//2
    lo_mask = (1 << nlo)-1
    low_sums = np.zeros(1 << nlo, dtype=np.int64)
    high_sums = np.zeros(1 << (nr-nlo), dtype=np.int64)
    weight = np.zeros(nr, dtype=np.int64)
    old, best, count = 0, 0, 0
    for step in range(1 << nl):
        left = step ^ (step >> 1)
        if step:
            flipped = lowbit[left ^ old]
            sign = 1 if (1 << flipped) & left else -1
            for b in range(nr):
                weight[b] += sign*pair_weights[flipped, b]
        old = left
        number_right = need-popcount[left]
        if not 0 <= number_right <= nr:
            continue
        for subset in range(1, len(low_sums)):
            low_sums[subset] = low_sums[subset & (subset-1)] + weight[lowbit[subset]]
        for subset in range(1, len(high_sums)):
            high_sums[subset] = high_sums[subset & (subset-1)] + weight[nlo+lowbit[subset]]
        for k in range(bounds[number_right],bounds[number_right+1]):
            r = right_masks[k]
            score = left_value[left]+right_value[r]+low_sums[r & lo_mask]+high_sums[r >> nlo]
            best = max(best, score)
            count += 1
    return best, count


def all_subset_maximum(patterns, length, need):
    # A contribution depending on at least three tied sites joins those sites
    # in one group. Choose balanced halves of whole groups. The identity
    # checked below leaves only individual cross-pair terms.
    groups = [{i} for i in range(length)]
    for mask in patterns:
        if mask.bit_count() < 3:
            continue
        taken = {i for i in range(length) if (mask >> i) & 1}
        joined = set().union(*(g for g in groups if g & taken))
        groups = [g for g in groups if not (g & taken)]+[joined]
    halves = [[],[]]
    for group in sorted(groups, key=lambda g:(-len(g),min(g))):
        min(halves, key=len).extend(sorted(group))
    nl,nr = map(len,halves)
    assert max(nl,nr) <= 20
    remap = {i:(side,j) for side,half in enumerate(halves) for j,i in enumerate(half)}
    arrays = [np.zeros(1 << n,dtype=np.int64) for n in (nl,nr)]
    pair_weights = np.zeros((nl,nr),dtype=np.int64)
    for mask, weight in patterns.items():
        parts = [0,0]
        for i,(side,j) in remap.items():
            if (mask >> i) & 1:
                parts[side] |= 1 << j
        if all(parts):
            assert parts[0].bit_count() == parts[1].bit_count() == 1
            pair_weights[parts[0].bit_length()-1,parts[1].bit_length()-1] += weight
        else:
            side = int(parts[1]!=0)
            arrays[side][parts[side]] += weight
    for side,n in enumerate((nl,nr)):
        # Sum all incidence masks contained in each subset of this half.
        for j in range(n):
            blocks = arrays[side].reshape(-1,2,1 << j)
            blocks[:,1,:] += blocks[:,0,:]
    cap = 1 << max(nl,nr)
    popcount = np.array([m.bit_count() for m in range(cap)],dtype=np.int64)
    lowbit = np.array([(m & -m).bit_length()-1 for m in range(cap)],dtype=np.int64)
    right_masks = np.argsort(popcount[:1 << nr])
    bounds = np.array([sum(comb(nr,i) for i in range(k)) for k in range(nr+2)])
    best,count = paired_max(*arrays,pair_weights,right_masks,bounds,lowbit,popcount,need)
    assert count == comb(length, need)
    return best


def maxima(n):
    if n not in SUPPORTED_SIZES:
        raise ValueError("This finite certificate supports only its listed sizes.")
    inner, ring = shells(n)
    extent=max(max(abs(x),abs(y)) for x,y,s in ring)
    circles=relevant_triples(np.array(ring,dtype=np.int64),n-len(inner))
    # Every strict or weak set admits a vertex of its complete order cell
    # where both selected and omitted sites are tied.
    assert circles
    strict=weak=0
    largest=0
    choices=0
    for u,v,d,th in circles:
        u,v,d,th=map(int,(u,v,d,th))
        core=inner.copy()
        ties=[]
        for x,y,s in ring:
            key=d*s-2*u*x-2*v*y
            if key < th: core.add((x,y))
            if key == th: ties.append((x,y))
        size=n-len(core)
        assert 0<size<len(ties)
        tied=cyclic_shell(ties,u,v,d)
        largest=max(largest,len(tied))
        base=bit_score(core, extent)
        increments=delta_patterns(core,tied)
        def value(mask):
            return base+sum(mult for pts,mult in increments.items() if mask&pts==pts)
        def arc(first):
            return sum(1<<((first+k)%len(tied)) for k in range(size))
        best_arc=max(value(arc(i)) for i in range(len(tied)))
        strict=max(strict,best_arc)
        if comb(len(tied),size)<=100000:
            options=combinations(range(len(tied)),size)
            best_weak=max(value(sum(1<<i for i in subset)) for subset in options)
            choices+=comb(len(tied),size)
        else:
            best_weak=base+all_subset_maximum(increments,len(tied),size)
            choices+=comb(len(tied),size)
        weak=max(weak,best_weak)
    return dict(n=n,strict=strict,weak=weak,circles=len(circles),
                max_shell=largest,enumerated_choices=choices)


def witness(entry):
    n = entry["n"]
    a,b,d = entry["center"]
    rad = isqrt(n)+4
    pts = [(x,y) for x in range(-rad,rad+1) for y in range(-rad,rad+1)]
    def key(p):
        x,y=p
        return (d*x-a)**2+(d*y-b)**2, -x, -y
    selected = sorted(pts, key=key)[:n]
    # Even before tie-breaking, no site outside the box can compete.
    assert (d*(rad+1)-max(abs(a),abs(b)))**2 > key(selected[-1])[0]
    disk = set(selected)
    remove, add = tuple(entry["remove"]), tuple(entry["add"])
    assert remove in disk and add not in disk
    changed = (disk-{remove}) | {add}
    extent = max(max(abs(x),abs(y)) for x,y in disk|changed)
    assert len(changed) == n
    return bit_score(disk,extent), bit_score(changed,extent)


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument('sizes',type=int,nargs='*')
    parser.add_argument('--data',type=Path,default=Path(__file__).with_name('disk-circumcenter-results.json'))
    args=parser.parse_args()
    data=json.loads(args.data.read_text(encoding='utf-8'))
    assert set(map(int,data)) == SUPPORTED_SIZES
    if any(n not in SUPPORTED_SIZES for n in args.sizes):
        parser.error("one or more sizes are absent from the finite certificate")
    for n in args.sizes or sorted(map(int,data)):
        e=data[str(n)]
        t=time.monotonic()
        tally=maxima(n)
        assert all(tally[k]==e[k] for k in tally)
        assert witness(e)==(e['parent'],e['witness'])
        print(n,tally['strict'],tally['weak'],e['witness'],
              tally['enumerated_choices'],round(time.monotonic()-t,2),'seconds',flush=True)
