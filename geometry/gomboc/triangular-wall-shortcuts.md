# Forbidden neighbors of triangular walls five or six steps from rest

Research directed by Taylor Bereiter. Proof development, computation and exact replay by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** On a homogeneous seventeen-edge polyhedron with one nondegenerate stable face, one nondegenerate unstable corner and no other equilibria, take any uphill tree along true edges of the polar rooted at the physical stable face. A triangular physical wall at depth five can share an edge with at most one of its ancestors at depths zero through three, in addition to its compulsory neighbor at depth four. At depth six, a triangular wall touching the stable face cannot also touch either of its ancestors at depths one and two. These restrictions hold for every face layout and every position of the unstable corner.

For example, label the selected path of walls from rest $F_0,F_1,\ldots,F_6$. Every consecutive pair shares an edge. If $F_6$ is triangular, its wall on the return path is $F_5$. The theorem rules out $F_0,F_1$ as the other two walls bordering that triangle. The depth-six conclusion alone eliminates **11,585** of the 168,825 assignments in the frozen starting atlas. The full set of geometric certificates in this note removes **44,736 assignments** across **540 of 540** layouts, leaving **124,089**. Every layout has at least one surviving assignment. [Prior physical and polar census](physical-and-polar-joint-census.md) · [Exact proof and marked cases](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-triangular-wall-shortcuts.zip)

## A triangular wall determines a cone in the polar

Use the physical centroid as origin. Write the wall inequalities $q_i\cdot x\le1$ and let $Q$ be the convex hull of the nine wall vectors. On a triangular wall $i$, exactly three other walls share sides with it. Call their labels $N$. For $j\in N$ denote by $v_j$ the triangle vertex opposite the edge shared with $j$. Its slack $s_j=1-q_j\cdot v_j$ lies in $(0,4]$, by the centered inclusion $-P/3\subset P$. The other two triangle vertices have zero slack on wall $j$. Testing at the three linearly independent $v_j$ proves

$$-q_i=\sum_{j\in N}\frac{q_j-q_i}{s_j}.$$

They are linearly independent because they are affinely independent and their plane has equation $q_i\cdot v=1$. Put $A=\sum 1/s_j$, $v=3/(4A)$ and $u_j=1/(As_j)-v/3$. Then $u_j,v\ge0$, $\sum u_j+v=1$, and

$$q_i=\sum_{j\in N}u_jq_j+\frac v3\left(4q_i+\sum_{j\in N}q_j\right).$$

The three neighboring vectors also cut off the simple vertex $q_i$ in $Q$. For any nonneighbor vertex $q_k$, the segment from $q_i$ to $q_k$ crosses their triangle. Indeed write $q_k-q_i$ in the three linearly independent incident edge directions at $q_i$. The coefficients are nonnegative by convexity. Their sum is greater than one since otherwise $q_k$ would belong to the tetrahedron of four other vertices. Dividing by that sum gives the intersection. This geometric cut and the centroid coefficient bound act simultaneously on all the other polar vectors. [Simple-vertex geometry](triangular-parallel-shadows.md) · [Physical centroid asymmetry](centered-asymmetry.md)

An optional test also represents the physical point $e=A^{-1}\sum_{j\in N}v_j/s_j$ on the triangle. Each neighboring wall takes the identical value $1-1/A$ on it. Every other polar vertex has no larger value, since its segment from $q_i$ crosses the neighbors' plane. The bound $A\ge3/4$ gives $1-1/A\ge-1/3$. With $|q_0|=1$, the already proved physical radius cutoff is $41/2$, so the new Gram vector $2e/41$ has norm at most one. A further optional variant includes all three actual vectors $2v_j/41$ with their supporting walls. [Radius bound](seventeen-edge-radius-20-5.md)

## Exhausting the rooted cases

Only six rooted shapes are possible for a nine-vertex polar uphill tree, including hypothetical replacements used for upstream comparison bounds. Number each path from the stable root at depth zero. If a triangular wall shares edges with two proper ancestors earlier than its parent, then its parent and those ancestors already account for all three of its neighbors. It is therefore a tree leaf. For any two specified ancestor depths the verifier enumerates every such leaf of all six shapes, identifies equivalent labelings and requires a certificate for every remaining combination. This gives the following full restrictions. The last column counts marks in the fixed atlas to which that particular theorem applies. [Six-tree proof](polar-coupled-280.md)

| Triangle depth | Two forbidden ancestor depths together | Abstract patterns checked | Starting assignments excluded |
|---|---|---:|---:|
| 5 | 0, 1 | 1 | 2,336 |
| 5 | 0, 2 | 1 | 926 |
| 5 | 0, 3 | 1 | 394 |
| 5 | 1, 2 | 1 | 2,018 |
| 5 | 1, 3 | 1 | 878 |
| 5 | 2, 3 | 1 | 2,926 |
| 6 | 0, 1 | 3 | 11,585 |
| 6 | 0, 2 | 3 | 2,487 |

These 8 depth restrictions together remove **22,229 distinct assignments** across **538 layouts**. The depth-six rule involves three abstract patterns and its exact integer replay checks 209 positive definite matrices. No additional choice of coordinates or physical peak is required for it.

## When the triangle contains the physical peak

Let $x$ be the farthest physical corner, $R=|x|$, $H=1/R^2$ and $z=Hx$. If a triangular wall $i$ contains $x$, let $h$ be the wall across the edge opposite $x$ and let $b_i$ be the physical mass fraction of the pyramid from the volume centroid to wall $i$. For every opposition source $g$, let $w_{gi}=3b_i(1-q_g\cdot c_i)$, where $c_i$ is the area centroid of this triangle. The mean of an affine function on a triangle is the average of its three vertex values. In particular,

$$w_{hi}=b_i(1-q_h\cdot x).$$

Write $Y$ for $H$ times the midpoint of the opposite edge. The physical midpoint belongs to both walls $i,h$ and $3Hc_i=z+2Y$. For all $g$ these give

$$H w_{gi}=b_i(3H-q_g\cdot z-2q_g\cdot Y),\qquad b_i(H-q_g\cdot z)\le H w_{gi}\le b_i(9H-q_g\cdot z).$$

The inequalities use $-3H\le q_g\cdot Y\le H$. They couple several opposition rows to the same mass and the same true physical peak. In the models that use both opposite-edge endpoints, write them as $(Y+D)/H$ and $(Y-D)/H$. The complementary tree rule determines which of their edges to the peak carry a true physical uphill arrow. For instance, when a physical edge touching the peak belongs to the physical tree, its other endpoint must point toward the peak. The comparison is only imposed for such guaranteed arrows. [Polar opposition weights](coupled-opposition-weights.md) · [Complementary spanning trees](shadow-pair.tex) · [Nearest polar face](nearest-polar-face.md)

## Reproducing the exclusions

Each bounded nonnegative barycentric weight gives a positive semidefinite multiple of the same Gram matrix. Weight-sum and vector identities become linear constraints on the lifted matrices. The verifier reconstructs these constraints and the rooted tree inequalities, applies the integer multipliers, and tests the coefficient matrices by reverse fraction-free elimination. The charge allowed by rounding must be below $10^{23}$. The maximum charge actually used is 0. The atlas assignments use **52 certificates and 3,063 positive definite matrices**. Under the fixed rule that matches the simple polar cone first, those receipts account for 43,601 assignments. The additional peak-triangle tests account for 1,135, and the two physical endpoints for 0.

Extract the archive and run `python -B -S replay.py`. Add `--full-prerequisites` to rerun the embedded prior supporting-plane proof, the six-tree arithmetic, and the radius bounds. The package checks its starting atlas, reconstructs the complete depth-family list, and regenerates the excluded stable-face masks for each physical tree. [Download the complete proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-triangular-wall-shortcuts.zip)
