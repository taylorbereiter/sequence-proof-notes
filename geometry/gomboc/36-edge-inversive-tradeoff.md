# A 36-edge deformation reduces the clearance of a balancing corner 1,843-fold

Research directed by Taylor Bereiter. Construction and exact verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

Alexander Reshetov's 14-face homogeneous polyhedron has one stable resting face, one saddle edge and two unstable corners. We changed the wall directions nonlinearly, retaining 14 faces, 36 edges and 24 corners. The smaller of the two unstable-corner clearances fell by a factor strictly between **1,843 and 1,844**. The new homogeneous solid has **two stable faces, two saddle edges and two unstable corners**. The verified upper bound for a homogeneous solid with exactly one stable face and one unstable corner remains 278 edges. [Reshetov's original paper, Appendix A](https://research.nvidia.com/sites/default/files/pubs/2014-03_A-unistable-polyhedron/polytop-ijcga-rev2.pdf) · [Prior equilibrium verification by Tancredi Schettini Gherardini](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce) · [Verified 278-edge example](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

## What the clearance measures

Let \(g\) be the uniform volume centroid, \(R=\max_{x\in P}|x-g|\), and \(v\) a strictly unstable corner. Moving a reference point \(c\) changes its balance inequalities \((v-c)\cdot(w-v)<0\), one for each edge from \(v\) to \(w\). At \(c=g\), the distance to the nearest bounding plane of this region, divided by \(R\), is

$$d(v)=\min_{w\sim v}\frac{-(v-g)\cdot(w-v)}{R\,|w-v|}.$$

This is the distance needed for an unrestricted reference point to reach a tie in one comparison. The volume centroid stays fixed in each reported equilibrium count. On the original solid the perpendicular projection realizing the smaller clearance lies outside the hull. On the new solid a reference point strictly inside the hull crosses the critical plane after a displacement of \(1.001\,d(v)R\). The checker constructs that point and tests every wall inequality with rational arithmetic. The designated corner loses its strict instability there, and another corner becomes unstable, leaving two in total.

| Uniform solid | Stable faces | Saddle edges | Unstable corners | Smaller clearance as a fraction of \(R\) |
|---|---:|---:|---:|---:|
| Reshetov's original | 1 | 1 | 2 | Between 0.8830077330 and 0.8830077331 |
| New rational deformation | 2 | 2 | 2 | Between 0.0004790905 and 0.0004790906 |

The corner attaining the smaller clearance is the intersection of walls 0, 10 and 12 in the original solid, and of walls 8, 10 and 11 in the new solid, using zero-based input labels. This comparison takes the smaller clearance separately on each solid. The true equilibrium counts and the squared ratio bounds are strict integer or rational comparisons.

## Construction and replay

Write the walls as \(q_i\cdot x\le1\). After a common scale change on the \(q_i\), apply a spherical inversion, translation and second inversion. The resulting map is \(p\mapsto(p-|p|^2a)/(1-2a\cdot p+|a|^2|p|^2)\). Subtract a positive weighted sum of the transformed wall points, apply a common linear map, and round the resulting coordinates. The exact rational data specify both hulls and the parameters. The checker reconstructs the transformed points, bounding the final coordinate discrepancy by \(2^{-45}\) in every component, and uses the recorded exact walls for all balance counts.

Extract the archive and run <code>python -B -S replay.py</code> with Python 3.11 or later. The first verifier clips each pair of planes against the remaining walls and integrates the exact volume centroid. The second enumerates all 364 triples of planes, constructs the supporting boundary independently, and encloses the centroid with outward-rounded integer arithmetic. The two agree on every equilibrium feature of each hull, including its incident walls. The packet contains the upstream MIT license.

The archive is 11,774 bytes. Its SHA-256 is <code>d8c872e788da11ed1d4997a37a15173a0759c7137361a21b7f25454cb716d322</code>. [Download both rational solids and the exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-36-edge-inversive-tradeoff.zip)
