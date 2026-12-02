# One eighth of a moving corner's full region is excluded in every affine metric

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Fix the same eight corners of the seventeen-edge layout-0 reference solid as in the earlier two-corner theorem. One remaining corner may move through its entire allowed line segment. The other may move anywhere in the closed tetrahedron obtained by shrinking its entire permissible region halfway toward its reference position. **Every resulting solid, after every invertible affine transformation, has at least two strictly unstable corners at its homogeneous volume centroid.** Uniformly moving the second corner in physical space, the theorem covers exactly one eighth of its available volume. Other eight-corner cores and the remaining region of this core are outside this result. [Exact coordinates, certificate and two independent replays](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-affine-half-pocket.zip)

## The full physical region

Use the chain's labels. The two moving corners are 0 and 1, corresponding to original atlas labels 4 and 0. Fix the remaining eight corners at their integer reference positions. The first tip stays on the intersection of the two fixed planes through the triples 268 and 478. In its terminal volume-ratio coordinate its full range is $0<t<1/3$. The lower endpoint is the base plane of its tetrahedron and at the upper endpoint vertices 9, 2 and 0 are collinear. These constraints use only the fixed core and corner 0. [Earlier proof for the full line](affine-fiber-layout-zero.md)

Let $x_1^*$ be the second tip's reference position. Use the point coordinates $q=(a,b,c)$ determined by

\[
x_1=x_1^*+a(x_3-x_1^*)+b(x_5-x_1^*)+c(x_9-x_1^*).
\]

Define $K$ to be the tetrahedron with vertices

\[
(-118650/54407,-7467254/2230687,-82899/54407),\quad
(1,0,0),\quad(0,1,0),\quad(0,0,1).
\]

**The exact physical domain is the product of the open line interval and the interior of $K$.** For necessity, collect the signed determinants of all face triangles with all other corners, omitting tests involving corner 0. Equalities impose coplanarity. The other tests give fourteen distinct nonconstant inequalities. Their intersection has four facets, given in the same coordinates by positive values of

\[
\begin{aligned}
61207-61207a+86018b-61207c,\qquad
123-123a-123b+527c,\\
1-a-b-c,\qquad 32431+87312a-32431b-32431c.
\end{aligned}
\]

The four displayed planes enclose $K$. For sufficiency, restore every test involving corner 0. The signed determinants are affine separately in $t$ and $q$. At both ends of the interval all determinants have the prescribed weak signs at the four vertices of $K$. Coplanarities vanish and each required strict support sign is attained at the reference solid. Interpolation on the product proves strict support throughout its interior. The finite calculation checks all the determinants with rational arithmetic. In particular $q=0$ is interior to $K$, so the entire closed tetrahedron $K/2$ lies in its interior. The linear map from $q$ to physical displacement is invertible. The volume fraction of $K/2$ is $1/8$ in either coordinate system.

## Balance throughout the central half

For any positive definite physical metric $M$, a corner which is not a strict distance maximum $x_i$ admits a neighbor $x_j$ with $(x_i-g)^TM(x_j-x_i)\ge0$, where $g$ is the true volume centroid. An edge step satisfying this inequality strictly increases squared distance from $g$, since the edge has positive length. Consequently a solid with a unique strictly unstable corner has a tree of such steps to that corner. Its second-farthest corner must step directly to the farthest. Ties among second-farthest corners allow any tied choice. [Tree and comparison matrix derivation](affine-fiber-layout-zero.md)

The checker considers every physical spanning tree, every possible root, and each tree neighbor as a candidate for the second-farthest corner. Each case requires nine uphill comparisons and the corresponding radius rankings. A nonnegative integer weighted sum of some of these required quantities is incompatible with their simultaneous nonnegativity whenever its matrix, after removing the positive volume denominator and reversing sign, is positive definite.

The true volume and first moment follow by summing the signed tetrahedral volumes and moments. Each comparison matrix has degree at most three in $t$ and total degree at most three in $q$. Its cubic Bernstein expansion on the product of the line interval and $K/2$ has 80 matrix coefficients. Positive definiteness of every coefficient implies positive definiteness throughout the product, including the boundary of $K/2$. We found 786 such weighted sums and checked their coverage of all 4,466 spanning trees and all 80,388 root and second-corner placements.

Two standard-library verifiers reconstruct all 62,880 symmetric matrices. One uses the seven-cell chain and polynomial polarization. The other computes the physical centroid from a different tetrahedralization and derives the coefficients from samples at vertices, edge trisections and face centroids of the parameter tetrahedron. They check positive definiteness using exact integer determinants. The second independently enumerates tree coverage.

After extracting the archive, run these commands from that directory.

~~~console
python -B -S affine-fiber-pocket-shape.py gomboc-chain19-geometry.zip
python -B -S affine-fiber-pocket-target-recheck.py gomboc-chain19-geometry.zip affine-fiber-0-full.json affine-fiber-pocket-target-prefix.json
~~~
