# How a second supporting plane constrains the balancing corner

Research directed by Taylor Bereiter. Proof development, computation and exact replay by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

In the frozen 544-layout census for seventeen-edge homogeneous mono-monostatic polyhedra, the tests below rule out **42,517 of the 266,837 surviving assignments (15.93%)**. Each assignment specifies the unstable corner, the tree of physical edges leading to it, and the stable face of the complementary tree. The exclusions affect **544 layouts** and leave **224,320 assignments** at this cutoff. Every layout retains at least one assignment. [Preceding combined census](shared-tetrahedra-atlas.md) · [First polar incidence theorem](nearest-polar-face.md) · [New exact certificates and per-assignment data](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-polar-supporting-planes.zip)

## Supporting planes in the polar

Place the uniform volume centroid at the origin. Write $q_i$ for the nine polar vertices, so the corresponding physical wall inequalities are $q_i\cdot y\le1$. Normalize the polar radius of the stable wall to one. The physical peak $x$ is the unique farthest corner. Write $R=|x|$, $z=x/R^2$ and $H=|z|^2=1/R^2$. The polar $Q$ contains the entire ball of radius $1/R$. The walls meeting at $x$ form a polar face $I$ whose plane is tangent to the ball at $z$.

For every other polar face $J$, the corresponding physical corner $y$ satisfies $|y|\le R$. Its supporting plane in the polar is $y\cdot q=1$, at distance $1/|y|\ge1/R$. Thus for any real coefficients $a_i$ indexed by $J$,

$$\left|\sum_{i\in J}a_i q_i\right|^2\;\ge\;H\left(\sum_{i\in J}a_i\right)^2.$$

When the coefficient sum is nonzero, divide by that sum to obtain a point on the supporting plane; the zero-sum case is immediate. In Gram matrix notation this says $G_{J,J}-H\mathbf1\mathbf1^\mathsf T$ is positive semidefinite. The same bound holds on the entire line of every true polar edge, so the checker may test points past either endpoint. For an uphill child $q_i$ and its parent $q_j$, the implemented tests evaluate $q_i+t(q_j-q_i)$ for $t=-1/8,-1/4,-1/2,-1,-2,-4,-8,-16$. The line condition requires a true edge lying in a boundary plane. Hypothetical replacements in an abstract uphill tree supply only comparison inequalities.

The distinction between the full line and the visible edge can already be seen in a planar slice. The segment joining $(1/2,1/8)$ to $(1,1/8)$ stays outside the centered disk of radius $1/4$. Its extended line passes within $1/8$ of the center. Such a segment cannot be a true polar edge when the centered ball has radius $1/4$.

A second polar face can be represented directly. For its physical corner $y$, set $w=y/R^2$. Then

$$|w|^2\le H,\qquad q_i\cdot w=H\ (i\in J),\qquad -3H\le q_i\cdot w\le H\quad(0\le i<9).$$

The upper bound expresses membership of $y$ in the physical polyhedron $P$. The lower bound follows from the uniform centroid inclusion $-P/3\subset P$. Every physical corner other than $x$ supplies a simultaneous second-face constraint. This gives an obstruction which can be reused on any layout with the same two marked sets of walls and the same polar tree. [Centroid inclusion](centered-asymmetry.md)

Two further identities can strengthen a test. Since the ball about the origin lies in $Q$, $-z$ is a convex combination of the polar vertices. Also, for four distinct vertices $a,c,b,d$ in cyclic order on the polar face at the peak, the line segments $ab$ and $cd$ meet. Consequently there are $u,v\in[0,1]$ such that $u q_a+(1-u)q_b=v q_c+(1-v)q_d$. Both identities hold in every realization with the specified peak and face incidences.

The optional wall-mass rows use $b_i$, the physical volume fraction pyramided from the physical centroid to wall $i$. Then $0\le4b_i\le1$, $\sum_i4b_i=4$, $\sum_i b_iq_i=0$, and the sum of $4b_i$ over walls through the peak is at most three by affine subspace concentration. For an opposition row $w_{hi}=3b_i(1-q_h\cdot c_i)$, the general upper bound is $12b_i$. It improves to $8b_i$ when the walls have a common corner, since the nonnegative affine slack on wall $i$ vanishes there and its area mean is at most two thirds of its maximum. The latter follows from the planar centroid asymmetry bound. [Freyer, Henk and Kipp, Theorem 1.1](https://arxiv.org/abs/2207.08477) · [Wall masses and opposition rows](nine-face-pyramid-masses.md)

The selected proof set uses the supporting-plane and opposition constraints. None of its certificates uses the optional ball-membership or wall-mass extension.

## Exact transfer to the atlas

The proof uses the six permitted rooted polar trees and the radius and centroid constraints established in the first polar incidence theorem. The Gram matrices include $z$ and, in a two-face test, $w$. When a coefficient lies in $[0,1]$, its product with a physical Gram matrix is positive semidefinite, as is the product with its complement. Their sum recovers the original Gram matrix. These lifted matrices express the displayed affine combinations as linear moment identities. A certificate producing a positive definite residual on every block contradicts the common normalized configuration. Rational extrapolation and additional opposition centers enter the same test. The reported total measures the combined methods at the frozen starting point.

The verifier selects one certificate per excluded assignment, testing a general face first, then an oriented triangular face, then a crossed pair of diagonals, then a second supporting face. Under that reproducible convention the counts are 38,677, 2,133, 0 and 1,707 respectively. At least one receipt applies to 3,329 assignments. The checker independently reconstructs both face incidences, the polar tree arrows and the cyclic wall order from the physical face atlas. It replays **102 certificates with 5,385 positive definite matrices** by integer elimination. The largest rounding charge is **0** against normalization $10^{23}$.

Extract the archive and run `python -B -S replay.py`. Add `--full-prerequisites` to verify the embedded first polar theorem and its six-tree and radius inputs in a fresh temporary directory. The complete starting ledger and the exported excluded-face masks are both included. The table in `structural.json` gives starting, removed and surviving counts by polar tree shape, unstable corner degree, and whether the stable wall touches that corner. The optional `after_shared_marks.py` reconstructs the starting ledger from the two preceding public archives. [Download the standalone supporting-plane proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-polar-supporting-planes.zip)
