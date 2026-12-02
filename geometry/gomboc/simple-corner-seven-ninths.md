# A three-edge corner leaves more than two-ninths of the solid behind

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** In a full-dimensional homogeneous convex polyhedron with exactly one strictly unstable vertex, take any vertex \(a\) having three incident edges. The tetrahedron \(T\) formed by \(a\) and its three neighbors occupies strictly less than \(7/9\) of the body's volume. Equivalently, the convex hull of all vertices except \(a\) retains strictly more than \(2/9\) of the volume. Both statements refer to balance about the true center of mass of the complete body. The number of stable faces is unrestricted.

In physical terms, if chopping off a single three-edge corner removes at least seven-ninths of the material, the original solid has at least two tips on which it can balance unstably. The sharp fraction remains open. [Standalone proof and exact certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-simple-corner-seven-ninths.zip)

## The cap and the position of the center

Use coordinates \(p=(p_1,p_2,p_3)\) with \(a=0\) and its three neighbors the standard basis. Throughout the body \(P\), all \(p_i\ge0\). The triangle \(\sum p_i=1\) cuts off exactly \(T\), since each of the three edges ends at its designated neighbor. All further vertices lie in \(\sum p_i\ge1\). Write \(e=|P|/|T|-1\) and \(D_i=4p_i(g)-1\) at the uniform centroid \(g\). The earlier corner theorem supplies

\[
 D_i\ge0,\qquad D=\sum_iD_i\le e,\qquad
 1+e\le\prod_i(1+D_i).
\]

For \(p\) in the cap \(\sum p_i\ge1\), put \(t=\sum p_i-1\). Coning the cap to \(p\) gives \(t\le e\) and \(e p_i+t\le e+(1+e)D_i\). Coning the whole body to a maximizer of \(p_i\) shows that its mean is at least a quarter of its maximum, hence \(p_i\le1+D_i\). These statements hold in any physical affine realization. [Proofs of the cap and volume inequalities](simple-corner-volume.md)

It suffices to exclude \(1/4<e\le2/7\), as the earlier certificate covers \(e\le1/4\). From the product inequality,

\[
 D\ge 3\big((1+e)^{1/3}-1\big)>23/100,
 \qquad (1+23/300)^3<5/4 .
\]

Put \(\beta_i=D_i/D\), so \(\beta\) is a nonnegative triple summing to one. Split this triangle through the three side midpoints. Its four closed pieces are the three corners \(\beta_i\ge1/2\), and the middle triangle where every \(\beta_i\le1/2\). Fix a piece, an upper bound \(E\ge e\), and let \(u_i=E\max\beta_i\) on that piece. The following convex polytope \(W\) contains \(P\):

\[
 p_i\ge0,\quad \sum p_i\le1+E,\quad p_i\le1+u_i,\quad
 E p_i+\sum p_i\le1+E+(1+E)u_i .
\]

Indeed, on the cap one may add \((E-e)p_i\le(E-e)(1+D_i)\) to the coning inequality. Every point of the original tetrahedron satisfies the displayed bounds directly.

For the metric calculation set the four reference vertices to \((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\); their centroid is zero. Here

\[
 g=\frac D4\sum_{i\ne a}\beta_i(v_i-v_a),
\]

where the three components are assigned in increasing order of the neighbor labels. Thus \(g\) lies in the convex hull of six points obtained by taking \(D\) at \(23/100\) or \(E\) and \(\beta\) at a vertex of its piece. The statement follows by taking a convex combination first in \(\beta\), then in \(D\).

## How an edge test forces a second unstable vertex

Consider a convex polytope \(W\) with \(g\) in its interior. The connected components of the points of \(W\) at distance at least \(r>0\) from \(g\) are represented by the vertices at distance at least \(r\), connected along edges entirely at that distance or farther. Distances may be measured using any positive definite quadratic metric.

To see this, radially expand from \(g\) to the boundary of \(W\), keeping points on the boundary fixed. The high part of each face that meets the open ball retracts to its high boundary by expanding from a relative-interior point of that face inside the ball. Such a point exists whenever any face point is inside, by a small move toward the relative interior. Each ray meets the open ball in an initial interval, so this expansion keeps the high part high. A face entirely outside the open ball has its entire connected boundary there and adds no connection between distinct boundary components. Finally, each high portion of an edge connects to a high endpoint. This argument includes equality at the threshold.

Partition the vertices of \(W\) into two groups and mark a point on every crossing edge. Choose two original corners \(x_1,x_2\) of \(T\), and a vertex \(y_i\) of \(W\) from the respective group for each corner. Write \(M\) for the physical metric and \(h=Mg\). If \((Mx_i-h)\cdot(y_i-x_i)\ge0\), distance from \(g\) cannot decrease along \([x_i,y_i]\). This includes the choice \(y_i=x_i\).

If both connections hold and every mark is strictly closer to \(g\) than either original corner, choose a radius strictly between the largest marked distance and the smaller corner distance. The two original corners lie in different high components of \(W\). Each such component meets \(P\) and its maximum distance on \(P\) exceeds the chosen radius. Thus each provides a local maximum on \(P\), since these finitely many closed components are separated. At a local maximum every incident edge has a strictly negative initial squared-distance derivative by strict convexity along segments. This gives two distinct strictly unstable vertices.

## Exact replay

Order the four original corners by decreasing distance from \(g\) with arbitrary tie breaking. There are four choices for the rank of \(a\). The verifier rebuilds every enclosing polytope from plane intersections. It checks rational linear inequalities on the six entries of \(M\) and three entries of \(h\), using the identity

\[
 |x-g|_M^2-|y-g|_M^2=x^\mathsf TMx-y^\mathsf TMy-2(x-y)\cdot h .
\]

Each cut must fail if there is just one unstable corner. Some mark must be at least as far as the lower witness, or some proposed connection must fail. We relax failure of a nonconstant connection to a weak inequality. In addition to the clipped-polytope test, the verifier admits the earlier separating-disk test in an enclosing tetrahedron. The common-center restrictions come from supporting directions of the six-point center hull and squared-norm inequalities for a ball enclosing those points. The earlier unrestricted center hull remains valid for the original disk test. At a terminal contradiction, a rational nonnegative combination of necessary inequalities gives \(-\operatorname{tr}(M)\ge0\), impossible for a physical metric. The verifier then checks that every branch is covered. [Earlier disk construction and metric inequalities](simple-corner-volume.md) · [Middle distance ranks](simple-corner-radius-rank.md)

| Rank of the three-edge corner | Excess covered | Inferences | Terminal rational contradictions |
| --- | --- | ---: | ---: |
| All four, prerequisite | \(e\le1/4\) | 2,287 | 1,375 |
| Farthest | \(e\le2/7\) | 14,600 | 6,899 |
| Second | \(e\le1/3\) | 176 | 113 |
| Third | \(e\le1/3\) | 2,494 | 1,410 |
| Nearest, third component at least half | \(1/4<e\le2/7\) | 2,652 | 1,631 |
| Nearest, second component at least half | \(1/4<e\le2/7\) | 2,415 | 1,476 |
| Nearest, middle triangle | \(1/4<e\le1/3\) | 2,359 | 1,664 |
| Nearest, first component at least half | \(1/4<e\le1/3\) | 2,242 | 1,453 |

The common covered range is \(e\le2/7\), equivalently \(|T|/|P|\ge7/9\). To replay all 29,225 inferences and the 553 reference realizations, extract the archive and run:

~~~console
python -B -S check_seven_ninths_ears.py
~~~

## Effect on the seventeen-edge search

Every ten-vertex seventeen-edge layout has at least six three-edge corners, so a proposed solution must pass this test at each one. Among the 553 frozen integer reference solids, the seven-ninths bound detects 443, compared with 390 at four-fifths. The 53 additional detections also apply to every invertible affine image of those specific solids because volume fractions are affine invariant. Earlier work already excludes their affine orbits. Realizations of the same layouts can have different volume fractions, and the minimum edge count remains open. [Reference solids and earlier exclusions](affine-peak-atlas.md)
