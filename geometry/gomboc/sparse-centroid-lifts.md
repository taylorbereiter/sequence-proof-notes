# How many edges are needed to move a projected volume centroid as far as possible?

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2026. Research note awaiting external mathematical review.

Fix a finite labeled set of horizontal sites $u_i$ spanning a two-dimensional polygon. For each label choose any real height $z_i$, and take the convex hull of $(u_i,z_i)$. Assume some choice gives a three-dimensional hull. Allow repeated sites and points on or inside the planar boundary. Measure the centroid using uniform volume in the three-dimensional hull.

**Sparse extremizers.** The maximum and minimum of every linear functional of the horizontal centroid are attained. An attaining lift can be chosen so that its number $v$ of true vertices, number $E$ of true edges and vertical facets satisfy

$$ E+\sum_{F\ {\rm vertical}} (|F|-3)\ \le\ 2v-2. $$

Here $|F|$ is the number of true vertices of the polygonal facet. If an attainable pair of horizontal centroid coordinates is prescribed, a realizing lift satisfies the same inequality with right-hand side $2v$. Prescribing just one attainable coordinate gives $2v-1$. In particular directional bounds for ten sites can be found with at most eighteen edges, and any attainable horizontal centroid vector can be matched with at most twenty.

## Linear moments for fixed projected triangles

Choose upper and lower triangulations of a lift's nonvertical facets. Their projections cover the planar polygon once on each side, ignoring shared boundaries. For a projected triangle with area $A$, horizontal vertices $u_i$ and linear interpolant to the three heights $z_i$, denote that interpolant by $L$. The barycentric integrals give

$$\int_T L=\frac A3\sum_i z_i,\qquad
\int_T xL=\frac A{12}\left((\sum_i u_i)(\sum_i z_i)+\sum_i u_i z_i\right).$$

Summing the upper triangles and subtracting the lower triangles yields volume and horizontal first moment, both linear in the heights while the projected triangulations are fixed. Requiring each triangle to support the lifted hull uses linear inequalities in the heights. These are the usual cones for lower and upper regular subdivisions. [Billera, Filliman and Sturmfels, *Constructions and complexity of secondary polytopes*](https://doi.org/10.1016/0001-8708%2890%2990077-Z)

## Compactness and the number of independent equations

Subtracting any affine function of the horizontal coordinates from all heights preserves volume and projected centroid. Set the heights at three fixed noncollinear labels to zero. Positive simultaneous rescaling of the heights preserves the projected centroid, so prescribe volume one. For every remaining site its lifted vertex or point, together with the three fixed labels, makes a tetrahedron inside the hull. If their projected triangle has area $A_0$, this implies $|z_i|\le 3/A_0$. In the normalized gauge the level set of volume one is compact. The volume and centroid are continuous there.

Among attaining lifts choose one with the least possible number of true vertices and then the least possible number of true edges. Retain one label for each of the $v$ true vertices. The remaining labels impose no local constraint, as their fixed projections belong to the polygon and any height in the corresponding closed fiber can be assigned to them. This reasoning remains valid at a degeneration since the true vertex projections throughout the deformation still span the same polygon.

Fix three noncollinear true-vertex sites to height zero by the affine gauge. A nonvertical true facet $F$ requires at most $|F|-3$ linear equations to keep its vertices on a single plane. Choose three of them with independent planar projections and interpolate the others. A vertical true facet already lies on a fixed plane from the projected edge, so it needs zero equations. Let $c$ be the sum of $|F|-3$ over the nonvertical facets. At most $c$ independent equations are required. In a sufficiently small neighborhood, all other defining conditions for retaining this incidence structure are strict inequalities: the excluded vertices lie strictly on the inner side of the corresponding facet, and all actual polygon corners on each vertical face retain their order and extremality. Keeping the supporting planes and these inequalities preserves the face lattice.

The height parameter has $v-3$ coordinates in this gauge. The volume normalization adds one linear condition on this local region. With $s$ prescribed horizontal centroid coordinates their moment equations add at most $s$ more. For a directional extremum set $s=0$. If $c<v-4-s$, a nonzero affine line of infinitesimal height changes then preserves incidence, volume and the specified coordinates. In the directional-extremum case the objective is linear on the volume-one slice and maximal in its relative interior, so it is constant along this line. Continue along it as long as the current incidence is preserved. The normalized heights remain bounded. At the endpoint the hull still has volume one and the same objective or specified coordinates.

At that endpoint a former vertex ceases to be extreme, or two former facets merge. To see this, take each fixed triangulated facet to its limit. The hulls are full-dimensional at the endpoint. Their finitely many facet planes have convergent subsequences and cover the limiting boundary. Each old facet with all of its true vertices still extreme retains dimension two, since three or more distinct collinear extreme points are impossible. Consequently if all old vertices remain distinct and extreme and the facet planes do not merge, all old facets and all their boundary adjacencies persist. There could then have been no endpoint. With the same true vertex count a merge strictly decreases the number of facets and, by Euler's relation, edges. Either event contradicts the selected lift. This proves $c\ge v-4-s$.

Summing the excess numbers of facet corners over all facets gives $\sum_F(|F|-3)=2E-3(2-v+E)=3v-6-E$. Subtracting the vertical terms and applying the lower bound on $c$ proves the claimed estimates.

## An exact six-site example

For the cyclic coordinates $(-3,-1),(-1,-3),(3,-2),(5,1),(2,4),(-2,3)$, the checker removes three affine height coordinates. The linear coplanarity equations for all quadruples divide the remaining three-dimensional height space into pointed polyhedral regions. Their extreme rays occur at intersections of pairs of independent coplanarity equations. There are 90 distinct oriented rays. For every ray the checker computes the centroid by both triangle integration and an independent tetrahedral decomposition. Of the 90 lifts, 42 have at most ten true edges. The convex hulls of the two lists of projected centroids agree, verified exactly in every edge-normal direction.

| Horizontal coordinate | Minimum | Maximum |
|---|---:|---:|
| $x$ | $3/26$ | $21/16$ |
| $y$ | $-5/52$ | $23/24$ |
| $2x-y$ | $-5/28$ | $71/32$ |

The sparse lift can differ from the original in the locations of equilibria. The conclusion concerns its horizontal centroid.

Download the archive and run `python -B -S e17dual_lift_extrema_check.py` to reproduce this example. [Proof and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/flat-limits-and-sparse-centroids.zip) · [Companion application to thin ten-vertex solids](ten-vertex-flat-limits.md)
