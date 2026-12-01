"""Enclose principal standard-deviation ratios of an integer-halfspace polyhedron."""
import argparse
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

from all_pairs_verify import cross, dot, ridges, total


def moments(planes):
    _, _, rings = ridges(planes)
    weights = []
    first = [[] for _ in range(3)]
    coordinates = [(i,j) for i in range(3) for j in range(i,3)]
    second = {ij: [] for ij in coordinates}
    for ring in rings:
        for b,c in zip(ring[1:-1], ring[2:]):
            a = ring[0]
            w = F(abs(dot(a,cross(b,c))),a[3]*b[3]*c[3])
            x = [[F(v[k],v[3]) for k in range(3)] for v in (a,b,c)]
            s = [sum(row[k] for row in x) for k in range(3)]
            weights.append(w)
            for i in range(3):
                first[i].append(w*s[i])
            for i,j in coordinates:
                second[i,j].append(w*(s[i]*s[j]+sum(row[i]*row[j] for row in x)))
    mass = total(weights)
    center = [total(part)/(4*mass) for part in first]
    covariance = [[F(0) for _ in range(3)] for _ in range(3)]
    for i,j in coordinates:
        covariance[i][j] = covariance[j][i] = total(second[i,j])/(20*mass)-center[i]*center[j]
    return covariance


def above(a, t):
    # Count strictly positive roots of the shifted real-rooted characteristic polynomial.
    u,v,w = (a[i][i]-t for i in range(3))
    x,y,z = a[0][1],a[0][2],a[1][2]
    coef = [1, -(u+v+w), u*v+u*w+v*w-x*x-y*y-z*z,
            -(u*v*w+2*x*y*z-u*z*z-v*y*y-w*x*x)]
    signs = [c>0 for c in coef if c]
    return sum(i!=j for i,j in zip(signs,signs[1:]))


def enclose(cov, bits, scale):
    trace = sum(cov[i][i] for i in range(3))
    if trace<=0:
        raise ValueError('Expected positive volume covariance')
    unit = 1 << bits
    a = [[v*unit//trace for v in row] for row in cov]
    # After division by unit the error in spectral norm is at most 3/unit (row sums).
    eig = []
    for k in range(3):
        low, high = -4, unit+4
        while high-low>1:
            mid = (low+high)//2
            if above(a,mid)>k:
                low=mid
            else:
                high=mid
        eig.append((low-3,high+3))
    if eig[-1][0]<=0:
        raise ValueError('Increase --bits for this strongly anisotropic input')
    def ratio(i,j):
        low = isqrt(eig[i][0]*scale*scale//eig[j][1])
        high = isqrt(eig[i][1]*scale*scale//eig[j][0])+1
        return [low,high,scale]
    return {name:ratio(i,j) for name,i,j in [('d1/d2',0,1),('d2/d3',1,2),('d1/d3',0,2)]}


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input',type=Path);cli.add_argument('--bits',type=int,default=80)
    cli.add_argument('--digits',type=int,default=8)
    args=cli.parse_args()
    if args.bits<12 or not 0<=args.digits<=20:
        cli.error('Use at least 12 bits and between 0 and 20 output digits.')
    planes=json.loads(args.input.read_bytes())['planes']
    if any(len(row)!=4 or any(type(v)!=int for v in row) or row[-1]<=0 for row in planes):
        raise ValueError('Expected exact integer halfspaces with strict origin containment')
    print(json.dumps(enclose(moments(planes),args.bits,10**args.digits),indent=2))
