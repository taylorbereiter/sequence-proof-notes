# A ten-corner solid with one unstable corner stays a positive distance from every two-layer arrangement

Research directed by Taylor Bereiter, with proof development by OpenAI Codex. December 2, 2026. Research note awaiting external review.

**There is a universal positive number $\varepsilon$ with the following property.** Take any full-dimensional homogeneous convex polyhedron with at most ten vertices and exactly one strictly unstable corner about its volume centroid. Choose any direction and place the solid between its two parallel supporting planes perpendicular to that direction. At least one vertex has distance **at least $\varepsilon$ times the plane separation from both planes**. This holds for all directions, at arbitrarily large aspect ratios, and with any number of stable faces. In particular it applies to every possible 17-edge prize solid.

The earlier result excluded corners lying *exactly* on two layers. This result also excludes arbitrarily close approaches to two layers in these normalized units. The proof establishes existence of a uniform gap and gives no numerical value for it. [Two-layer impossibility and exact planar certificates](prismatoid-eleven-corner-outline.md)

## A compact normalization that preserves the layer measurement

For a nonzero linear functional $h$, set $m=\min_P h$, $M=\max_P h$ and $s_v=(h(v)-m)/(M-m)$ at each vertex $v$. Define

$$
D(P)=\min_{h\ne0}\ \max_{v\in\mathrm{vert}(P)}\min\{s_v,1-s_v\}.
$$

The minimum is attained because the unit directions are compact and the width of a fixed full-dimensional polyhedron is positive in every direction. Every invertible affine map carries the set of normalized heights onto itself by changing the functional. Thus $D(P)$ is invariant even under arbitrary stretches and shears.

Suppose there were a sequence of the stated solids for which $D(P)$ tends to zero. Pass to a fixed number of labeled vertices. In each solid choose a maximum-volume tetrahedron on four of its vertices and send the four chosen vertices to $0,e_1,e_2,e_3$ by an invertible affine map. Relabel so these are always the first four. Each barycentric coordinate of each other vertex then has absolute value at most one, since replacing the corresponding vertex of the tetrahedron multiplies its signed volume by that coordinate. The normalized vertex lists therefore have a convergent subsequence. Their limiting hull $K$ is full-dimensional because it still contains the reference tetrahedron.

The centroids converge to the volume centroid of $K$. Indeed the convex hulls converge in Hausdorff distance, and their indicator functions converge off the boundary of $K$. The boundary has zero volume and all the hulls lie in one bounded box, so their volumes and first moments converge. The limit has positive volume. Also pass to a convergent subsequence of unit layer normals. The widths remain bounded below by the minimum width of the fixed tetrahedron. Since the defects tend to zero, every limiting labeled point lies on one of two distinct parallel supporting planes.

## Keeping track of a possibly degenerating physical metric

On each original solid select a neighbor $y$ at each vertex $x$ other than its unique strictly unstable corner so that $(x-g)\cdot(y-x)\ge0$, with $g$ the volume centroid. Such an edge exists by the tangent cone at a vertex. Each move strictly increases distance to $g$, so these choices form a rooted tree. Pass to a subsequence on which the labeled tree and its root are fixed.

In normalized coordinates the original dot product is represented by a positive definite matrix. Divide it by its trace, preserving every comparison, and pass to a limit matrix $H$. It is positive semidefinite of trace one. With $x_i$ the limiting labeled points and $g$ the limiting centroid, every selected edge satisfies

$$
(x_i-g)^{\mathsf T}H(x_j-x_i)\ge0 .
$$

Choose a linear map $L$ of the same rank as $H$ with $H=L^{\mathsf T}L$. Consider the points $L(x_i-g)$ and their convex hull. If this image has two strictly unstable corners about zero, select one different from the image of the prescribed root. Start from a label at the chosen corner. Follow its path to the root and examine the first edge that leaves that image point. Strict instability gives a negative dot product, contradicting the limiting comparison. This handles both coinciding labels and labels which cease to be extreme.

- If $H$ has rank three, the image is a full-dimensional homogeneous two-layer body with at most ten vertices, centered at its volume centroid. The two-layer theorem gives at least two strictly unstable corners.
- If $H$ has rank two, identify its range isometrically with the plane. The two rows of $L$ extend to an invertible three-dimensional linear map. The image is the orthogonal shadow of this affine copy of $K$, about its projected volume centroid. Every such shadow with at most ten vertices has at least two strictly unstable corners. [Planar consequence for every direction](equilibria-in-projection.md)
- If $H$ has rank one, the image is a nontrivial interval with zero in its interior. Both endpoints are strictly unstable in the one-dimensional sense used by the dot-product argument.

These cases exhaust the possible limits. The contradiction proves the uniform positive separation.
