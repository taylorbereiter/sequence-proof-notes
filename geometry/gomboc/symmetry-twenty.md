# Geometric symmetry requires at least twenty edges

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

**Theorem.** Let a full-dimensional homogeneous convex three-dimensional polyhedron have exactly one stable and one unstable equilibrium about its volume centroid. Suppose all equilibria are nondegenerate. If the solid has a nonidentity Euclidean symmetry, then it has at least **20 edges**. In particular, every possible prize solid with 17, 18 or 19 edges has trivial geometric symmetry. The unrestricted project bounds remain 17 through 278 edges. [Current bounds and certificates](README.md)

## Counting the edges from the mirror section

The following assertion applies to every convex three-dimensional polyhedron invariant under reflection in a plane through its interior. Write $k$ for the number of true sides in the section by that plane, and $E$ for the number of true edges of the polyhedron. Then

\[
E\ge 2k-2+\lceil 2k/3\rceil.
\]

The section is also the orthogonal projection, since the midpoint of each point and its reflection belongs to the polyhedron. Let $v,f$ denote the numbers of individually fixed vertices and facets. Let $A,B$ be the numbers of exchanged vertex pairs and facet pairs. Let $p$ count edges whose endpoints are exchanged and $b$ count edges fixed pointwise.

Every fixed vertex is extreme in the section. A reversed edge is perpendicular to the mirror and has a distinct midpoint there. Its two incident facet planes contain the perpendicular direction and give distinct supporting lines of the section, so this midpoint is a true corner as well. The relative interior of an invariant facet can give only a side of the section. A point in the relative interior of a noninvariant facet cannot lie in the mirror, as it would then also belong to its distinct reflected facet. At an interior point of an edge lying in the mirror, the section contains an open segment along that edge. These alternatives exhaust the boundary strata, giving $k=v+p$.

Taking the polar about any interior point on the mirror exchanges vertices with facets and leaves the side count of the planar section unchanged. Indeed the polar section is the planar polar of the original projection. The two facets incident to a pointwise-fixed edge must be exchanged. An invariant facet would extend on both sides of the mirror within its own plane, while an edge of that facet lying in the mirror would force the facet to one side. Conversely the two facets incident to a reversed edge are invariant. Thus $k=f+b$.

A reversed edge uses its own pair of vertices, so $p\le A$. The dual inequality is $b\le B$. At a fixed vertex, the incident facet normals span three dimensions. All fixed-facet normals lie in the mirror, so some nonfixed facet pair is incident there. Each such pair accounts for at most two fixed vertices, because two distinct facet planes intersect in at most a line and a line contains at most two extreme points of a convex body. Hence $v\le2B$, and dually $f\le2A$. Adding yields

\[
2k=v+f+p+b\le3(A+B).
\]

Euler's formula now gives $E=v+2A+f+2B-2=2k-2+2(A+B)-(p+b)\ge 2k-2+A+B$, as claimed.

### Sharpness of the counting inequality

For every integer $k\ge3$ a convex mirror-symmetric polyhedron attains this edge count when its equilibria are unrestricted. First let $k=3m$, $m\ge3$. Take a strictly convex $m$-gon $G$, meaning here that every vertex has interior angle less than $\pi$. On each of the two edges incident to a corner $V_i$, mark a point close to $V_i$. Call these two points its shoulders. Choose them so that the corner triangles bounded by the shoulders and their corner are disjoint. Choose $A$ strictly inside the corner triangle at $V_0$, on the segment from $V_0$ to the midpoint of its shoulder chord.

Take the double pyramid over $G$ with apices at unit height above and below $A$. In the upper half its ridges project to the segments $AV_i$. Cut the original polygon to a $3m$-gon $Q$ as follows. Replace each corner by its first shoulder, a point $P_i$ and its second shoulder, in boundary order. Set $P_0=A$. For $i>0$ choose $P_i$ on $AV_i$ sufficiently close to $V_i$ to be strictly inside its corner triangle. These are convex cuts within disjoint corner triangles. Every shoulder and every $P_i$ is a true corner.

Intersect the double pyramid with the vertical prism over $Q$. The retained upper ridges are the segments above $AP_i$ for $i>0$. The ridge towards $V_0$ exits the retained domain immediately at $A$. The upper surface still has all $m$ facets because each retains a segment of its base edge. The $2m$ shoulders have height zero and each of the $m$ points $P_i$ lifts to a positive-height vertex and its reflection. The $2m$ sides with a $P_i$ endpoint each give one vertical facet. Thus the solid has $4m$ vertices, $4m$ facets and $8m-2$ edges. At each shoulder just one upper facet, its lower reflection and one vertical facet meet, so the vertex is simple.

For $m=2$ use the hexagonal hull of $(2,0),(-2,0)$ and $(\pm1,\pm1)$, with upper height $1-|y|$ and lower height its negative. It has eight vertices, eight facets and fourteen edges. Its four zero-height vertices are simple. For $m=1$ take a tetrahedron whose mirror contains one edge and bisects the opposite edge perpendicularly. Its triangular section has two fixed simple vertices.

For each of these solids, cut off one or two distinct fixed simple vertices by small vertical planes. Each cut clips one corner of the section, preserving the other corners, and replaces a simple vertex by a triangular face. It adds one section side and three edges. The cut sizes can be chosen so small that their neighborhoods are disjoint. This attains the stated lower bound for $k=3m+1$ and $k=3m+2$ as well. These examples establish the extremal count for mirror sections alone.

## Ruling out smaller symmetric prize solids

For a prize solid a mirror section must have at least eight true sides. The section inherits the unique nearest and farthest equilibrium of the uniform volume centroid. Its boundary consists of two paths on which the distance from the centroid increases. A half-turn inside either path can increase that distance by at most a factor of three, by the centroid inequality. For a section with seven sides, 24 possible angular orders cover the remaining configurations. Subdivision gives 55 systems in which a positive integral combination of necessary linear inequalities is a strictly negative constant. The complete derivation and exact checks are public. [Eight-side proof and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/mirror-section-eight-sides.zip)

The counting inequality at $k=8$ requires $E\ge20$. Every symmetry fixes the volume centroid and the unique unstable corner. Its action on the plane perpendicular to their common line is therefore a rotation or a reflection. The existing rotation bound gives $E\ge10n\ge20$ for any rotation of order $n\ge2$. These cases exhaust the possible nonidentity symmetries. [Rotation proof](rotation-orbits.pdf) · [Earlier symmetry classification by Domokos, Lángi and Várkonyi](https://doi.org/10.1007/s00605-023-01847-w)

In particular the previous necessary mirror pattern 519 has no symmetric qualifying realization. Its asymmetric realizations remain part of the general search. [Earlier map-519 census](seventeen-edge-mirror.md)

## The first possible edge count with a mirror

At twenty edges the mirror section must be an octagon. The inequalities above force $A+B=p+b=6$, $A=p$, $B=b$. Also $8-p=v\le 2b$ and $8-b=f\le2p$, so $p$ is 2, 3 or 4.

Choose the mirror as the horizontal plane. Above each point of the projected octagon the solid has a vertical segment from the mirror to a concave piecewise affine upper surface. Mark the $p$ octagon corners with positive height. Every nonfixed vertex is one endpoint of the vertical edge at a marked corner, since $A=p$. The upper surface therefore has no vertex projecting to the interior or to the relative interior of an octagon side. Each of its $b$ nonvertical facets contains a pointwise-fixed edge, since $B=b$. The projected facet is a tile cut out by noncrossing octagon diagonals. Its zero-height corners are exactly the two endpoints of one boundary edge. Indeed the zero set of its affine height lies on a supporting line, and a line cannot contain three extreme points. The vertical facets are exactly the boundary sides with a marked endpoint.

Consequently one can enumerate all candidates by marking two, three or four corners of an octagon and cutting it with $b-1$ noncrossing diagonals. Keep the cuts for which every tile has exactly two unmarked corners that form a boundary edge, and there are $b$ such edges. After cyclic relabeling and reversal there are **13 presentations**. Four have two marked corners, five have three and four have four. The complete three-dimensional face lattices are pairwise nonisomorphic. The enumeration establishes necessary incidence patterns. Their equilibrium feasibility requires further tests. This count applies to realizations with a mirror at twenty edges. A realization with a rotation and no mirror obeys the rotation theorem separately. [Octagon enumeration and coordinate labels](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/twenty-edge-mirror-patterns.zip)

There are 317 labeled choices of a fixed unstable corner and fixed stable facet among these 13 patterns. Projecting the tetrahedra of a decomposition of the solid onto the mirror section rules out **191** of those choices. Each of the 13 patterns still has at least one unexcluded choice.

To verify these exclusions, write $q_i$ for the eight planar corners and $q_8$ for the stable foot, about the true volume centroid. Rescale the unstable corner to unit norm. On the paths from the stable side to the unstable corner each step $x\to y$ satisfies $x\cdot y\ge |x|^2$. The two possible steps from $q_8$ to the stable edge endpoints have equality. Every corner $q$ satisfies $-3|q_8|^2\le q_8\cdot q\le |q_8|^2$ by the stable support line and centroid asymmetry. The radius ratio is at most nine. It exceeds three, because the nine total arm steps turn through $2\pi$ and Jensen's inequality gives $(R/r)^2\ge\sec^9(2\pi/9)>9$.

If two corners' paths first meet at $b$ after $d$ total steps, their dot product is at least $-|b|^2\cos^{d+1}(\pi/(d+1))$. For an obtuse endpoint separation $\theta$, the two paths' cosine products bound their combined relative radii by $\cos^d(\theta/d)$, by the spherical triangle inequality and Jensen. Maximizing $(-\cos\theta)\cos^d(\theta/d)$ gives the stated constant. Acute separations satisfy the bound immediately. The finite checker rounds these constants upwards.

Cone from a chosen true vertex over triangulations of the nonincident faces. Let $\lambda_t>0$ be the volume fraction of a resulting tetrahedron and let $c_t$ be the sum of its four projected vertices, counting a repeated projection with its multiplicity. The true centroid condition gives $\sum_t\lambda_t c_t=0$. Every matrix $X_t=\lambda_t(q_i\cdot q_j)_{ij}$ is positive semidefinite, its entries have magnitude at most $\lambda_t$, and the sum of its unstable-corner diagonal entries over all tetrahedra is one. Taking the dot product of the centroid identity with each $q_j$ gives linear equalities in these matrices. The geometric inequalities above apply to each matrix individually.

For each excluded choice the file gives signed integer multipliers of the equalities, nonnegative integer multipliers of the inequalities, and a positive definite integer matrix for each tetrahedron. The verifier adds the nonnegative contributions to $10^{10}$ times the total unstable diagonal, using the equalities freely. The resulting linear form has sum of absolute coefficients strictly below $10^{10}$ in every tetrahedron block. Its absolute value is therefore smaller than $10^{10}\sum_t\lambda_t=10^{10}$, a contradiction. These proofs use the centroid of the three-dimensional solid, allowing its section to have a different area centroid.
