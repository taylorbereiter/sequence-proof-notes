# An entire moving-corner family has at least two unstable tips after every affine deformation

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Take the published ten-corner specimen for seventeen-edge layout 0. Keep its nine corners other than original atlas corner 4 fixed. Put corner 4 anywhere that preserves the physical face layout, and apply any invertible affine transformation to the whole solid. At its true uniform volume centroid the resulting solid has **at least two strictly unstable corners**. This covers arbitrary stretches, shears and their compositions. The same statement holds for every sufficiently small change in the fixed nine-corner configuration that admits this layout. [Proof data and independent exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-affine-fiber-layout-zero.zip)

Thus tuning the end corner and the physical metric together cannot yield the prize body from these cores. The neighborhood size is not quantified. More distant nine-corner cores of layout 0 remain open, as does the minimum edge count. [Earlier fixed-metric family](chain19-fibers.md) · [Earlier all-vertical-stretches test](chain19-stretch.md)

## Every allowable position of the corner

Use the template-19 labels. The moving corner is 0 in these labels and 4 in the original atlas. Its incident faces are the triangle \((0,2,4)\) and two polygons with vertex cycles \((6,9,2,0,8)\) and \((7,8,0,4)\). The latter two planes are already fixed by the triples \((2,6,8)\) and \((4,7,8)\) of retained vertices. Their intersection line passes through corner 8. Hence a completion of the prescribed faces must put corner 0 somewhere on this line.

Set \(t\) equal to the ratio of the volumes of the tetrahedra \((0,2,4,8)\) and \((2,4,8,9)\). The plane \((2,4,8)\) is transverse to the intersection line. Consequently \(t\), with the positive orientation on the physical side of this triangle, determines corner 0 uniquely and affinely. The exact face signs give \(0<t<1/3\); the original ratio is \(1/4\). The fixed nine vertices and this ratio therefore describe every allowed completion, even without imposing the other chart coordinates explicitly. [Reconstruction and face inequalities](chain19-coordinates.md)

## How a single unstable tip would force a tree

Work before the affine transformation, with position vectors \(x_i(t)\) and uniform centroid \(g(t)\). Any invertible affine map sends the centroid to the centroid. Its effect on displacements is a positive definite metric \(M=A^\mathsf T A\), where \(A\) is the linear part. An incident edge \(i\to j\) is uphill from \(i\) when

\[
 (x_i-g)^\mathsf T M(x_j-x_i)\ge0 .
\]

The squared distance from \(g\) increases strictly along such a step because \((x_j-x_i)^\mathsf TM(x_j-x_i)>0\). Every corner other than a strictly unstable one has an uphill neighbor.

If there were just one unstable corner \(r\), it would be the unique farthest corner. Choose \(s\) of greatest distance among the others, breaking ties arbitrarily. Every step from \(s\) to a vertex other than \(r\) has strictly negative initial derivative, by the squared-distance difference formula. Thus \(s\) must be adjacent to \(r\) and \(s\to r\) must be uphill. Choosing an uphill parent at every nonroot produces a spanning tree directed toward \(r\). In addition to those parent inequalities, we can use that \(r\) is at least as far as \(s\), and \(s\) is at least as far as every other nonroot vertex.

## Cubic matrices and exact separation

The total volume of the seven chain tetrahedra is affine in \(t\) and their total first moment is quadratic or lower. Write \(g=G/W\) with \(W>0\), \(W\) affine and \(G\) of degree at most two. Multiplying each uphill or squared-distance comparison by \(W\) expresses it as \(\operatorname{tr}(M H(t))\ge0\) for a symmetric \(3\times3\) matrix polynomial \(H\) of degree at most three. For an uphill comparison one uses the symmetric product of \(Wx_i-G\) with \(x_j-x_i\). For a radius comparison \(i\ge j\), one uses the symmetric product of \(W(x_i+x_j)-2G\) with \(x_i-x_j\). A common positive factor on a matrix does not affect its inequality.

For each of 667 certificates the archive supplies positive integer weights on a subset of required comparisons. In the cubic Bernstein basis on \(0\le t\le1/3\), **each of the four coefficient matrices of the negative weighted sum is positive definite**. As the basis functions are nonnegative and sum to one, the negative weighted sum is positive definite throughout the closed interval. Its trace product with any positive definite \(M\) must be strictly positive. This contradicts the proposed comparisons. The exact check proves all 2,668 positive-definiteness statements by three rational principal minors per matrix.

The independent verifier builds its matrices from four exact geometries at \(t=0,1/9,2/9,1/3\). At each value it integrates the uniform centroid by coning a triangulation of the physical boundary from corner 3. It reconstructs the four Bernstein coefficients of each cubic from these values. It then enumerates all 4,466 undirected spanning trees of the physical graph. After choosing a root and a possible runner-up from its children, there are 80,388 combinations. For every combination some certified contradiction uses only its required inequalities. This enumeration is independent of the discovery branching order. The endpoints in polynomial interpolation are limits of the family; the theorem concerns realizations with the original strict face incidences.

## Why it also covers nearby nine-corner cores

Fix the original affine coordinate frame and the positive per-comparison normalizing factors from this certificate. In a neighborhood of the given physical core, the two incident planes and the specified last-volume ratio still determine \(x_0(t)\) by an invertible three-by-three linear system. The coefficients of its affine motion, the signed tetrahedral volumes and first moments, and all the matrix cubics therefore depend continuously on the nine fixed vertices.

At the certified core all the negative weighted sums are positive definite on the compact interval \([0,1/3]\), including both endpoints. There are finitely many such matrices. Continuity supplies an \(\epsilon>0\) and a neighborhood of the core in which all these sums remain positive definite on \([0,1/3+\epsilon]\). The signed support determinant for the quadruple \((9,2,0,1)\) is a nonzero constant times \(1-3t\) at the original core. Its simple root and the permitted side persist for nearby cores. After shrinking the neighborhood if necessary, all genuine completions therefore satisfy \(0<t<1/3+\epsilon\). Every such solid has the same physical graph and is covered by the same spanning-tree contradiction.

## Reproduction

Extract the archive and run:

~~~console
python -B -S affine-fiber-recheck.py gomboc-chain19-geometry.zip affine-fiber-0-full.json
~~~

The independent verifier uses only the Python standard library. The discovery program uses numerical linear programming to select multipliers, and the published proofs use exclusively exact integer and rational tests. The frozen starting coordinate archive is included.
