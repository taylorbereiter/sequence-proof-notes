# When can a triangular face be the whole outline?

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. External mathematical review is pending.

Take a solid with a triangular face. Can you look along one direction so the outline of the solid is exactly that triangle? Keep the sphere of viewing directions unrestricted, including views oblique to the face.

**Every convex three-dimensional polyhedron with at least seven faces has a projectively equivalent shape for which none of its triangular faces is a whole parallel outline.** Conversely, any individual triangular face can be made a whole parallel outline with all other vertices projecting strictly inside it. Projective transformations preserve the face connections and send straight lines to straight lines. They can change this property. Invertible affine transformations preserve it.

On each of the 556 ten-corner, seventeen-edge layouts in our frozen census, we exhibit one shape of each kind and exclude a single strictly unstable corner under every affine deformation of both shapes. This gives **1,112 distinct affine orbits**, along with open neighborhoods in the associated realization spaces, across the 556 layouts. Other realizations can still qualify. [First 556-orbit enumeration and cutoff](https://github.com/taylorbereiter/sequence-proof-notes/blob/6cbd159/geometry/gomboc/affine-peak-atlas.md)

## Testing a given triangular face

Let $F$ be the triangle with vertices $a_1,a_2,a_3$ in a convex polyhedron $P$. Fix an affine height $t$ that vanishes on $F$ and is positive elsewhere in $P$. Extend the three barycentric coordinates $\lambda_i$ on the plane of $F$ affinely to space with $\sum_i\lambda_i=1$. Put

$$c_i=\min_{v\text{ a corner outside }F}\frac{\lambda_i(v)}{t(v)},\qquad s=c_1+c_2+c_3.$$

For a parallel projection onto $F$'s plane the coordinates of the projected point are $\lambda_i(x)-d_i t(x)$ for three constants summing to zero. Conversely all such triples describe parallel projections onto this plane. Thus the projected points are in the triangle precisely when $d_i\le c_i$ for all $i$, possible precisely when $s\ge0$. Strict interior for every outside corner is possible precisely when $s>0$. This proves the test for the ordinary perpendicular outline of a suitable viewing direction as well, since projecting along the same rays from the plane of $F$ to their perpendicular viewing plane is an affine isomorphism.

The planes $\lambda_i-c_i t=0$ support the three faces adjoining $F$. Each contains the edge opposite $a_i$ and an outside vertex attaining the minimum, and every vertex satisfies the inward inequality. If $s>0$, these three adjacent supporting planes and $F$ enclose a tetrahedron containing $P$. This can be seen from the four nonnegative barycentric coordinates $\lambda_i-c_i t$ and $s t$, whose sum is one and whose affine span has dimension three.

Place the origin anywhere inside $P$, and write the face inequalities as $q_j\cdot x\le1$. These $q_j$ are the vertices of its polar $Q$. Write $v$ for the polar vertex corresponding to $F$, $v_1,v_2,v_3$ for its neighbors, and $D_v=\operatorname{conv}(v,v_1,v_2,v_3)$. The sign of $s$ distinguishes the position of the origin inside, on, or outside this tetrahedron. Indeed, normalize each of the four face slacks to equal one at the origin. The identity $\sum_i(\lambda_i-c_i t)+s t=1$ then writes the origin in barycentric coordinates for $D_v$. The three coefficients at $v_i$ are strictly positive, being the values of their slacks at the origin. The remaining coefficient is $s t(0)$ and has the sign of $s$.

## A common point after deleting simple corners

For any full-dimensional convex three-polytope $Q$ with at least seven vertices, let $K_v$ be the convex hull of all its vertices except $v$. Then **the intersection of $\operatorname{int} K_v$ over all simple vertices $v$ meets $\operatorname{int} Q$**. A simple vertex has exactly three neighbors. With no simple vertices choose any interior point.

Consider any group of at most four simple vertices. The other vertices include at least three noncollinear points, since there are at least seven extreme points and no three are collinear. If the retained points span space, their convex hull has interior and lies in every $K_v$ in this group. Otherwise they span a plane $H$. Some side of $H$ contains at least two vertices. To see this, suppose each side contained at most one. With only one off-plane vertex, every planar vertex is connected to it by an edge on which linear height increases toward it. With one vertex on each side, each planar vertex has an increasing edge to the unique upper vertex and a decreasing edge to the unique lower vertex. This uses the fact that an edge direction improves any linear functional at a vertex which does not already maximize it. Each such pole has more than three neighbors, contradicting that the off-plane vertices were selected as simple.

Fix a retained triangle in $H$ and a side containing at least two vertices. After deleting any one selected vertex, at least one vertex on that side remains. The tetrahedra joining the fixed triangle to one such remaining vertex for each deletion have a common open ball. A point just above the relative interior of the common base is strictly inside all finitely many tetrahedra. Helly's theorem for open convex sets in three dimensions now gives a common point of all the deletion interiors.

The same argument gives a classification when every vertex is eligible for deletion. **For at least seven vertices, the intersection of all single-vertex deletion hulls has empty interior precisely when all but one vertex lie in a plane, or when all but two lie in a plane and the two exceptions are on opposite sides.** In these two arrangements, deleting an exceptional vertex confines the common intersection to the plane, directly in the first case and by intersecting the two closed halfspaces in the second. In every other arrangement the common-ball argument works for every group of at most four deletions.

## Changing the outline while preserving the projective class

For a simple vertex $v$, the plane through its three neighbors separates $v$ from the remaining vertices, allowing other vertices in that plane. In coordinates based on its three edge rays, $v$ is zero and the three neighbors are the coordinate unit points. The whole polytope lies in the positive orthant. Any other vertex whose coordinate sum is less than one would lie in their tetrahedron and could not be extreme. Consequently $\operatorname{int}K_v$ misses the entire closed tetrahedron $D_v$. If two nonadjacent simple vertices are considered, the interiors of their corner tetrahedra are disjoint by the same separation, since all four vertices of either tetrahedron remain after the other deletion.

The projective map $x\mapsto x/(1-h\cdot x)$ is defined throughout $P$ for every $h\in\operatorname{int} Q$ and takes its polar to $Q-h$. Thus the choice of $h$ controls all the triangular outlines at once. Take $h$ in the common deletion interior just proved. It is outside every closed $D_v$, so no triangular face can be the entire parallel outline, even with other vertices projecting onto the boundary. Conversely, for any chosen triangular face take $h\in\operatorname{int} D_v$. That face then has a strict parallel outline. The construction of a drawing inside one preselected face is also the familiar Schlegel diagram with its projection center moved to infinity. A further consequence for a fixed physical body is that triangular faces admitting strict full parallel outlines must meet pairwise along edges. [Rote, *Realizing Planar Graphs as Convex Polytopes*](https://page.mi.fu-berlin.de/rote/Papers/pdf/Realizing%2Bplanar%2Bgraphs%2Bas%2Bconvex%2Bpolytopes.pdf)

## What a whole-face outline implies for the mass

Suppose a parallel projection of a uniform polyhedron onto the plane of any face $F$ has image exactly $F$. Let $h(x)$ be the length of its fiber over $x\in F$, measured from the face along a fixed unit vector into the solid. Let $b_F$ be the fraction of the solid's volume in the pyramid joining the volume centroid to $F$. Uniform area measure on $F$ gives

$$b_F=\frac{\mathbb E[h^2]}{6(\mathbb E[h])^2}\ge\frac16.$$

Each fiber has halfway height at its midpoint. Its contribution to the total first height moment is proportional to $h^2/2$ and to volume is proportional to $h$. In the ratio forming $b_F$, the normal component of the fiber direction cancels. Equality requires constant fiber length almost everywhere and hence an oblique prism, by convexity and closedness. In particular a strict triangular full outline has mass strictly greater than $1/6$.

## Checking the seventeen-edge application

The archive specifies a rational projective transformation for each of the 556 original integer solids. It checks the new shapes both by the three barycentric minima and by a separate determinant test in the polar. Both tests give strictly negative results at every triangular face. It then exhausts the affine orbit of each new shape by the five-edge metric theorem, which uses the projection result for at most ten vertices. Each new orbit achieves exactly two strict unstable corners. No stable-face or mirror condition enters this computation. [Underlying metric theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/37f8977/geometry/gomboc/affine-peak-orbits.md)

The second enumeration covers 42,403,708 independent labeled five-edge choices and 2,919,490 positive definite choices. Different choices can give the same metric. As in the first atlas, compactness excludes a single unstable corner in an open neighborhood of each complete orbit. The two neighborhoods for each layout may be chosen disjoint because the triangular silhouette inequalities have strictly opposite signs.

Extract the archive and run **python -B -S check_triangle_shadow_orbits.py --workers 7**. A single map identifier, for instance **158**, restricts the replay. The first-population affine enumeration has its own linked archive above. [Download the second population and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-opposite-affine-orbits.zip)
