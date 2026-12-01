# How much mass must a seven- or eight-vertex core leave out?

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Research note awaiting external review.

In a homogeneous convex solid with at most seven vertices, the uniform center of mass can move by **10% of the distance to the nearest vertex** and there will still be at least two strictly unstable vertices about the displaced point. For eight vertices the corresponding guaranteed displacement is **2%**. The displacement may point in any direction. These are guaranteed tolerances. Their optimal values are open.

This gives an explicit constraint on a possible seventeen-edge Gömböcedron. Follow uphill edges from each corner toward its unique unstable corner and choose one such route from each corner, consistently, to form a tree. **Every connected set of seven corners in that tree must leave more than $2/453$ of the volume outside its convex hull.** Every connected set of eight must leave more than $2/2093$ outside. The same inequalities apply for every choice of uphill tree. A set may omit the original unstable corner.

## A radial dip on every rooted tree

Let $K$ be a full-dimensional homogeneous convex three-polyhedron. Center coordinates at its volume centroid, and write its vertices as $x_i$. Take any rooted tree on these vertices. Write $D_7=100$ and $D_8=2500$. For $n=7,8$ and any $K$ on $n$ vertices, one child $i$ and its parent $j$ have some $z$ on their segment with

$$|z|^2<(1-1/D_n)|x_i|^2.$$

The segment need not be a boundary edge. We prove the statement with integer certificates for all 48 rooted tree shapes on seven vertices and all 115 on eight vertices. The following argument describes precisely what the arithmetic verifies.

Scale so that $\sum_i|x_i|^2=1$. Adjoin a perpendicular unit vector in a fourth dimension and form the Gram matrix $G$ with this vector first. Every matrix entry has absolute value at most one. For each selected vertex $h$, triangulate the solid by coning from $x_h$ to triangulated facets not containing it. Let $w_{hi}$ be the fraction of its volume in tetrahedra containing $x_i$, for $i\ne h$. The uniform tetrahedron centroid formula gives

$$0\le w_{hi}\le1,\quad \sum_{i\ne h} w_{hi}=3,\qquad x_h+\sum_{i\ne h} w_{hi}x_i=0.$$

For each selected $h,i$ take two additional positive semidefinite matrices, $A_{hi}=w_{hi}G$ and $B_{hi}=(1-w_{hi})G$. The model requires $A_{hi}+B_{hi}=G$, $\sum_{i\ne h} A_{hi}=3G$, and the displayed centroid identity dotted with each physical vertex vector. It imposes the perpendicularity and trace identities on every matrix. These are necessary linear constraints on the enlarged list of matrices. No independence between the actual weights is assumed.

For the denominator $D$ in a given certificate, failure of the asserted dip gives, for each sampled positive integer $k$ and every child-parent pair $i,j$,

$$D|(k-1)x_i+x_j|^2-(D-1)k^2|x_i|^2\ge0.$$

This is a linear inequality in $G$ and remains true for each nonnegative scalar multiple. The checker builds these inequalities from the parents and sample integers. Some certificates establish a stronger result with $D<D_n$.

Each certificate lists integer equality multipliers and nonnegative integer inequality multipliers. From their sum (equalities added, inequalities subtracted) subtract $dG_{00}$ for the positive integer $d$ recorded in the file. At any true realization the resulting linear expression is at most $-d$. The checker proves its value is greater than $-d$, as follows. For each symmetric coefficient matrix, halve and round its off-diagonal entries down to integers and add a nonnegative integer pad $p$ to its diagonal. Fraction-free elimination verifies positive definiteness of this integer matrix. Restoring the original coefficients costs at most $mp+o$ on the base Gram matrix, where $m=n+1$ is its dimension and $o$ is the number of rounded entries, because its entries are bounded by one. For its two weighted copies indexed by $h,i$, the combined error costs at most the worst such bound over the two, since their weights sum to one. The checker multiplies the maximum bound by one plus the number of such pairs and requires the result to be strictly below $d$. The nonnegative inner products of the padded matrices with the positive semidefinite Gram matrices now give the contradiction.

The replay generates all possible parent arrays with each parent earlier than its child. Every finite rooted tree admits such a labeling. Sorting the child subtrees recursively gives a complete canonical shape, and the checker requires exactly one certified representative for every shape. For fewer vertices, attach repeated copies of an existing vertex as leaves until the target count is reached. A star triangulation based at a repeated label uses its original geometric vertex, and all unused copies can have coefficient zero. A zero-length edge cannot supply the strict dip, so an original edge still supplies it.

## From a dip to a change in center of mass

Suppose each chosen directed edge is uphill about a reference point $c$. This means $(x_i-c)\cdot(x_j-x_i)\ge0$ at the child. For any displacement $y=t(x_j-x_i)$ with $0\le t\le1$,

$$|x_i+y|^2-|x_i|^2\ge 2c\cdot y+|y|^2\ge-|c|^2.$$

Consequently a rooted uphill tree requires $|c|>\min_i|x_i|/\sqrt{D_n}$. If there is only one strictly unstable vertex about $c$, such a tree exists. Indeed, every other vertex has an incident edge of nonnegative radial derivative, because the incident directions generate its tangent cone. The squared distance to $c$ increases strictly by the end of each chosen edge. The finite process must terminate at the unique peak. This proves the displacement theorem.

Now let $P$ be a qualifying seventeen-edge solid and let $K$ be the hull of a connected seven- or eight-vertex set in one such tree. Root the restricted tree at the member closest in tree distance to the original root. Every remaining directed edge is uphill about $g_P$. Write $r,R$ for the centered inradius and circumradius of $P$, $M=1-|K|/|P|$, and $b=|g_K-g_P|$. A hull of zero volume satisfies the claim immediately. Otherwise its selected corners are extreme, and each is at distance at least $r-b$ from $g_K$. The mandatory dip gives $b>r/(1+\sqrt{D_n})$. The barycenter of the portion outside $K$ is within $R$ of $g_P$, so $b\le RM/(1-M)$. Combining these with the previously proved $R/r<41/2$ gives

$$ M>\frac{1}{1+(41/2)(1+\sqrt{D_n})}.$$

This bound concerns the volume of the union of the discarded material. It need not be divided equally among the omitted vertices. [Seventeen-edge radius bound](seventeen-edge-radius-20-5.md)

For pairwise nonadjacent simple vertices, their corner tetrahedra partition the material removed by their simultaneous deletion. There is also a linear test using the three incident walls of each deleted corner. Let $s_i$ be the distance of its matched neighbor from wall $i$ divided by the distance of $g_P$ from the wall, and let $\mu$ be that tetrahedron's mass fraction. In coordinates with the three neighbors at the unit vectors, $(g_P)_i=1/s_i$ and the cut tetrahedron has centroid $(1/4,1/4,1/4)$. The single-corner centroid bound gives $\mu(4\sum_i1/s_i-2)\le1$. Since every $s_i\le4$, this implies $4\mu\le s_i$ for each $i$. Thus, when deletion leaves a connected seven- or eight-corner subtree, **the sum of one freely chosen matched wall distance ratio per deleted corner must exceed four times the corresponding mass floor**. [Single-corner shift](simple-corner-centroid.md) · [Matched wall distances](corner-volume-slacks.md) · [Simultaneous corner cuts](seventeen-edge-corner-cores.md)

## A volume bound without connectivity

There is a weaker conclusion for **any** full-dimensional subpolyhedron $K\subseteq P$ with at most $n$ vertices, where $P$ is any homogeneous convex polyhedron with a unique strictly unstable vertex. It requires no seventeen-edge assumption. With $e=1/D_n$ and the preceding definition of $M$, we have $M>(e/9)^3$.

First center each body at its own centroid. If $aK\subseteq P\subseteq bK$, $0<a\le b$, take a farthest vertex of $K$ as root. For each other vertex $x$, the directions of $x$ and the root can be joined in $P$ at radii at least $a|x|$. From both starting boundary points a segment of nondecreasing radius reaches a vertex, followed by uphill edges to the unique peak. Lift the directions of this path to the boundary of $K$. The lifted path stays at radius at least $(a/b)|x|$. At any positive radius threshold, two retained vertices connected on the boundary are connected by whole retained edges. For a facet cut by the open ball, project its retained portion to its perimeter from a point inside both the facet and the ball. An uncut facet has connected perimeter. This proves the edge connectivity assertion. Give each edge the weight equal to the minimum radius anywhere on it. A maximum-weight spanning tree gives each vertex a path to the root with the largest possible minimum edge weight, by the edge exchange argument. In particular its own parent edge stays above or at $(a/b)|x|$. The dip theorem forces $(a/b)^2<1-e$. [Boundary connectivity in detail](radial-repair-distance.md)

Return to $K\subseteq P$ with $g_P=0$. For any unit direction $u$, write $h_P,h_K$ for the support values in that direction and $W=h_P(u)+h_P(-u)$. A copy of $P$ shrunk about a maximizing point by $(h_P-h_K)/W$ lies wholly in the discarded cap except on its base plane, so $h_K\ge h_P-M^{1/3}W$. Coning from a vertex maximizing in the opposite direction gives $h_P(-u)\le3h_P(u)$ by the tetrahedron centroid formula. Thus $W\le4h_P(u)$. The identity for the discarded barycenter gives

$$-\frac{M}{1-M}h_P(u)\le u\cdot g_K\le\frac{3M}{1-M}h_P(u).$$

Writing $s=M^{1/3}$, the support inequalities sandwich $K-g_K$ between $P$ scaled by $1-4s-3M/(1-M)$ and by $1+M/(1-M)$. If $s\le e/9$, both factors are positive. Their ratio (also the corresponding inner-to-outer ratio when sandwiching $P$ by $K-g_K$) is $1-4s-4s^3(1-s)\ge1-e/2$, using $0<e\le1$. Its square exceeds $1-e$, contradicting the preceding paragraph. This proves the unconditional volume gap.

## Reproduction

Extract the certificate archive and run Python 3 with `python -B -S replay.py`. The calculation uses Python integers and the standard library. The seventeen-edge consequence also uses the previously linked radius theorem. These conditions apply across layouts and do not by themselves exclude seventeen edges. [Certificate archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-small-core-peak-margins.zip)
