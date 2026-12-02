# Two peaks persist throughout every convex filling of two simplified Gömböcedron candidates

Research directed by Taylor Bereiter. Construction, mathematical development and exact checks by OpenAI Codex. These shapes descend from Tancredi Schettini Gherardini’s MIT-licensed construction. Computational research note, December 3, 2026. External mathematical review is pending. [Original construction](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)

A new 242-edge solid has one stable face, one saddle edge and two unstable corners at its uniform center of mass. An attempted repair can put back any of the original corners that were removed to construct it. Every such repair retains both unstable corners. The same conclusion holds even if an arbitrary convex amount of material is added within the envelope described below. The 262-edge example admits the same proof. The verified upper bound on the minimum for a qualifying solid remains 278 edges. [Coordinates, exact certificates and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-convex-fill-peaks.zip) · [278-edge construction](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

## The two exact families

Write \(O\) for the existing 278-edge solid and \(K\) for one of the two new examples. In each row, \(H=\operatorname{conv}(K\cup O)\). Every convex body \(P\) with \(K\subseteq P\subseteq H\), under uniform volume density, has a strict local maximum of distance from its centroid at each of two specified corners. Both corners are common to \(K\) and \(H\).

| Inner solid \(K\) | Corners of \(K\) | Faces of \(K\) | Edges of outer hull \(H\) | Maximum certified centroid displacement from coordinate origin |
|---:|---:|---:|---:|---:|
| 242 edges | 117 | 127 | 255 | less than 0.054849 |
| 262 edges | 138 | 126 | 274 | less than 0.001974 |

These bounds and the radius 0.1 below use the common coordinate units of the released source. The 242-edge specimen arose by removing 20 proposed input corners and placing two new apices. The 262-edge specimen arose by removing 14 and placing one apex. Taking a convex hull determines which remaining input points are actual corners. Two additional near examples in the archive have 260 edges with balances \((1,1,2)\) and 265 edges with \((2,1,1)\), in stable, saddle, unstable order. Their uniform counts have separate certificates.

## Why arbitrary convex fillers keep both peaks

Let \(g_A\) denote the volume centroid of a body \(A\). Suppose \(|g_K|<c\) and \(H\) lies inside a ball of radius \(R\) about the origin. For any measurable intermediate solid \(P\), the fraction of its volume contributed by \(P\setminus K\) is at most \(f=1-\mathrm{vol}(K)/\mathrm{vol}(H)\). Its centroid is the volume-weighted average over these two pieces, so \(|g_P|<c+Rf\). The checker uses \(c=10^{-5}\), \(R=3\), and exact volumes to prove the two bounds in the table.

For each of two retained corners \(v\), the checker verifies, at every other corner \(y\) of \(H\),

\[
              v\cdot(v-y)>\tfrac{1}{10}|v-y|.
\]

By convex combination and the triangle inequality, \(v\cdot(v-x)\ge |v-x|/10\) throughout \(H\). Put \(t=v-x\). The squared-distance difference from \(g_P\) satisfies

\[
 |v-g_P|^2-|x-g_P|^2
 \ge \bigl(2(1/10-|g_P|)-|t|\bigr)|t|.
\]

Each centroid bound is below \(1/10\). The right side is strictly positive in a punctured neighborhood of each retained corner. Thus the two strict unstable points persist for every convex filling in the specified interval. Cutting away a retained tip or extending the new hull beyond \(H\) changes the hypotheses.

## Replaying the result

Extract the archive and run `python -B replay.py` with NumPy and SciPy installed. Two geometry programs independently reconstruct the original equilibrium counts of each new example and compare all features with the stored reports. The script reconstructs the inner and outer hulls by clipping pairs of integer planes, checks the convex hull identity in both directions, and integrates each volume twice by changing the tetrahedralization and its reference point. All containment tests, volume bounds and direction inequalities use rational arithmetic. The archive includes the upstream license.
