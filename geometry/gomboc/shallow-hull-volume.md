# How much of a ten-corner solid lies beyond its unstable corner’s nearest tree levels?

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research preprint awaiting external mathematical review.

Imagine drawing an arrow from each corner to a neighbor along which distance from the center of mass increases from the outset. If a homogeneous convex polyhedron has a unique strictly unstable corner, the arrows can be chosen to form a tree ending there. The theorem applies to every such choice. In a **ten-corner** solid, take the convex hull of the corners within the indicated number of tree edges of the unstable corner, including that corner itself. A substantial fraction of the solid’s volume must lie outside this hull.

| Maximum number of tree edges | Volume strictly outside the hull | Bound using only the elementary argument below |
|---:|---:|---:|
| 1 | More than 36.9% | More than 36.9% |
| 2 | More than 27.5% | More than 25% |
| 3 | More than 15% | More than 11% |

Volume fractions equal mass fractions because the material is homogeneous. The two improvements in the middle column use the project’s earlier ten-vertex theorem, which leaves 46 possible rooted tree shapes. The right column considers every possible depth histogram on ten vertices. The number of stable faces is unrestricted. [Earlier 46-shape certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-673-shadow-trees.zip) · [Exact calculations and 502 census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shallow-hull-volume.zip)

## Projecting toward the unstable corner

Center the solid $P$ of unit volume at its volume centroid. Let $p$ be the unique strictly unstable corner. Every farthest corner is strictly unstable, hence $R=|p|$ is the maximum vertex distance. For every other corner $x$ choose an uphill neighbor $y$ with $x\cdot(y-x)\ge0$. Along that edge the squared radius strictly increases, so these choices give a tree rooted at $p$. Use the scalar projection $L(x)=p\cdot x/R^2$, whose maximum equals one.

At tree depth $d\ge1$, the projection is at least $-c_d$, where $c_1=0$ and $c_d=\cos^{d+1}(\pi/(d+1))$. Indeed, the ratio of child to parent radii is at most the cosine of their angle. If the endpoint angle from $p$ is $\theta\ge\pi/2$, the sum of the successive angles is at least $\theta$. Concavity of the logarithm of cosine on $[0,\pi/2)$ bounds the product of the $d$ cosines by $\cos^d(\theta/d)$. Maximizing $-\cos\theta\cos^d(\theta/d)$ on $[\pi/2,\pi]$ gives $\theta=d\pi/(d+1)$ for $d\ge2$. Nonnegative projections satisfy the bound directly. Increases in $d$ can only weaken the worst-case bound, as a zero-angle step may be inserted. Write $C$ for an upper bound on $c_D$ at the maximum tree depth $D$.

Choose any set $S$ of corners containing $p$ and let $K=\operatorname{conv} S$. If $K$ has zero volume, all of $P$’s volume lies outside it. Otherwise triangulate $K$ from $p$. Each tetrahedron has centroid equal to the mean of $p$ and three distinct other corners. Let $A$ be one minus the sum of the three largest $c_d$ among the other selected corners, using their depths in the original tree. Every tetrahedral centroid projects to at least $A/4$, so $L(g_K)\ge A/4$. The argument works for disconnected selections as well.

## How low can the omitted mass lie?

Put $M=1-|K|$. The simple estimate $L\ge-C$ gives $M>A/(A+4C)$ when $A>0$. Strictness follows because an omitted set of positive volume has mean projection strictly above the minimum supporting plane.

For the sharper estimate, let $m$ be the actual minimum projection. A copy of $P$ scaled by $s\in[0,1]$ about $p$ stays within $P$. Its volume is $s^3$, and all of it lies above level $1-s(1-m)$. Thus the bottom $v$-quantile of projection for the uniform volume measure is at least $1-(1+C)(1-v)^{1/3}$. Among all regions of volume $M$, the lowest projection integral is attained by the bottom slab of volume $M$. Integrating the quantile bound over $0\le v\le M$ and using the total first moment zero gives

$$\Psi(M)=A(1-M)+4M-3(1+C)\big[1-(1-M)^{4/3}\big]\le0.$$

If $3C<1$, every tetrahedron of a fan of $P$ from $p$ has strictly positive projected centroid, contradicting the zero mean. For $C\ge1/3$, the function $\Psi$ is convex on $[0,1]$ and $\Psi(1)=1-3C\le0$. Consequently $\Psi(m_0)>0$ proves $M>m_0$. The sign may be checked entirely with integers by cubing

$$3(1+C)(1-m_0)^{4/3}>3(1+C)-A(1-m_0)-4m_0.$$

For ten corners the nine positive-depth vertices have an ordered composition of nine as their layer sizes. Testing all $2^8=256$ compositions gives the right column. The verifier also reads the 46 surviving shape signatures, checks their exact digest against the earlier release, and derives the middle column. Rational alternating-series bounds on $\pi$ and cosine certify every angular bound used in these tests.

## A refinement for layout 502

On a known layout, some triples cannot be boundary triangles of $K$. If the plane through the three selected corners has selected corners strictly on both sides, or contains the apex $p$, the triple contributes no positive-volume cell in the apex fan. Restricting the maximum triple opposition accordingly can raise $A$. When the omitted corners are pairwise nonadjacent simple corners, their individual corner tetrahedra partition the omitted volume. Their projected means are bounded by averaging the four respective depth estimates. [Geometry and oriented tetrahedra of layout 502](layout-502-realizations.md)

As a separate application of the simple projection estimate, the verifier checks the 2,112 marked trees in the included 502 search list. It compares each retained set with the earlier 5% and 1% connected-root estimates at seven and eight corners, using zero as the prior floor for disconnected sets or nine corners. The face and ear refinements improve 4,994 marked seven-corner selections across 643 trees, 628 eight-corner selections across 263 trees, and 17 nine-corner selections across 17 trees. For tree mask 109265 rooted at corner 4, two distinct independent-corner deletions each leave strictly more than $125/752$ of the volume outside the retained hull. The census concerns conditions on realizations. Layout 502 remains open. [Earlier connected-core bounds](connected-core-volume.md)

Extract the accompanying archive and run `python -B -S e17dual_502_radial_mass.py`. The script uses the Python standard library. The separate earlier 46-shape archive provides its full integer certificates and replayer.
