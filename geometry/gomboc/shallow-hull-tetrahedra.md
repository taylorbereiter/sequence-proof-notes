# More than 41.6% of a ten-corner solid lies outside the first uphill tree level

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research preprint awaiting external mathematical review.

Assess equilibrium of a homogeneous convex three-polyhedron relative to its volume centroid, and suppose exactly one corner is strictly unstable. Choose any uphill tree terminating at that corner. For each $k$, take the convex hull of all corners within $k$ tree edges of the unstable corner. The following fractions of the **entire solid’s volume** lie strictly outside that hull.

| Depth $k$ | Ten corners | Ten corners using only elementary geometry | Any number of corners |
|---:|---:|---:|---:|
| 1 | More than 41.6% | More than 41.6% | More than 22% |
| 2 | More than 30.25% | More than 28.3% | More than 14.4% |
| 3 | More than 16.35% | More than 12.2% | More than 6% |

The first column incorporates the published certificate excluding 673 of the 719 ten-vertex rooted tree shapes. The other columns use elementary geometry and rational arithmetic. These bounds hold for every choice of uphill neighbors and every number of stable resting faces. [Previous shallow-hull bounds and definitions](shallow-hull-volume.md) · [46-shape prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-673-shadow-trees.zip) · [Exact proof and corrected verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shallow-hull-tetrahedra-v2.zip)

## Projection inside a tetrahedron

Set the volume to one, set the volume centroid to the origin, and write $p$ for the unique unstable corner. It is a farthest corner. The projection $L(x)=p\cdot x/|p|^2$ equals one at $p$ and is at most one everywhere. The projection of a corner at depth $d\ge1$ is at least $-c_d$, where $c_d=\cos^{d+1}(\pi/(d+1))$. For a selected hull $K$ containing $p$, let $A$ be one minus the sum of the three largest $c_d$ among the other selected corners. Coning $K$ from $p$ gives $L(g_K)\ge A/4$ when $K$ has positive volume. A zero-volume hull leaves all the volume outside. [Proof of the angular and centroid inequalities](shallow-hull-volume.md)

Triangulate the full solid $P$ from $p$. Each tetrahedron uses three **distinct** other vertices. Let $d_1,d_2,d_3$ be the three largest depths among all vertices besides $p$, counting vertices individually. Order the other three projections $q_1\le q_2\le q_3$ in each tetrahedron. The order-statistic inequality gives $q_i\ge -c_{d_i}$, with $d_1\ge d_2\ge d_3$. For the last column one may simply use $q_i\ge-1$.

Fix a rational scalar $t$. Let $J$ be the expectation of $(t-L)_+=\max(t-L,0)$ for a uniform point of the solid. Within a tetrahedron the projection is the barycentric average of its four vertex projections. The uniform barycentric distribution is the same on every tetrahedron. Thus the tetrahedral expectation is convex in each $q_i$ separately. Replace each $q_i$ by a mixture of its lower endpoint and one, with mixture mean $q_i$. Successive convexity bounds the expectation above by that of a mixture of eight endpoint tetrahedra. The three interpolations preserve the mean projection exactly. The synthetic triples need no geometric realization. Applying this bound to each physical tetrahedron and mixing by their volumes preserves the mean of $P$, which is zero.

For each of the eight endpoint choices compute its mean $m_j$ and its hinge expectation $J_j$. If no zero-mean mixture exists, the tree is impossible. Otherwise an upper bound $J_*$ for $J$ is the maximum among all single $J_j$ with $m_j=0$ and all two-term zero-mean mixtures with opposite signs of $m_j$. This exhausts the extrema because the mixing weights are nonnegative and satisfy two linear equalities, one for total weight and one for mean.

The computations use only rational arithmetic. If $q_0,q_1,q_2,q_3$ are the four vertex projections, the hinge expectation is $-1/4$ times the third divided difference of $f(x)=(t-x)_+^4$ at those four values. The simplex integral formula for divided differences follows by iterating the fundamental theorem of calculus. It states that the uniform tetrahedral average of $f'''$ equals $3!$ times its third divided difference. Since $f'''(x)=-24(t-x)_+$, this gives the factor $-1/4$. At repeated knots use $f^{(j)}(q)/j!$ for a divided difference of order $j$ on identical arguments. All derivatives through order three exist including at $q=t$.

## Converting the tail estimate to volume

Write $M=1-|K|$. The pointwise inequality $(t-L)_+\ge t-L$ on the omitted region and nonnegativity elsewhere give

$$J_*\ge J\ge Mt-\int_{P\setminus K}L=Mt+\int_KL\ge Mt+(1-M)A/4.$$

For every $t<A/4$ this yields $M\ge (A/4-J_*)/(A/4-t)$. The verifier tries a finite rational grid of $t$ values and proves a strictly larger lower bound than each percentage in the table. The grid supplies concrete witnesses; optimality of its cutoffs is unnecessary.

At ten corners the calculation checks all $2^8=256$ compositions of nine nonroot vertices into nonempty depth levels, then repeats with the 46 shape signatures in the cited prerequisite. For any number of corners, $A$ may be set to $1,5/8,1/4$ at depths one, two, three respectively. Run `python -B -S e17dual_502_volume_tail.py` after extracting the archive. The verifier uses the Python standard library.

The first verifier could represent a zero divided difference as a Python floating-point zero. That allowed subsequent nonzero mixture values to inherit floating-point arithmetic. Version 2 retains rational zero throughout and checks the type of every computed upper bound. A new extraction reproduced all bounds and cutoff values in the table.
