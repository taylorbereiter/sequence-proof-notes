# Mirror symmetry requires at least twenty-five edges, and a mono-unstable prismatoid needs a ten-corner shadow

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. External mathematical review is pending.

**Any uniform convex polyhedron with exactly one stable and one unstable equilibrium, all equilibria nondegenerate, and a plane of reflection has at least 25 edges.** The same planar theorem yields a condition on solids supported on two layers.

Let a full-dimensional convex polyhedron of uniform density have all its vertices in two distinct parallel planes. Project it orthogonally onto a plane parallel to those planes. **If the solid has exactly one strictly unstable corner about its volume centroid, the outline of its projection has at least ten true corners.** This holds at every separation of the planes, for every relative displacement of their vertex sets, and with any number of stable equilibria.

In particular, a homogeneous prismatoid with at most nine vertices has at least two strictly unstable corners. At ten vertices, a single strictly unstable corner requires every vertex to project to a different true corner of the outline.

A corner $v$ is strictly unstable about $z$ if the plane through $v$ perpendicular to $v-z$ meets the solid only at $v$. The planar version uses a line. The result follows from a sharp transfer of centroids valid for all convex bodies in three dimensions and nine integer certificates for polygons.

## Where the projected centroid can lie

Let $P$ be any full-dimensional convex body in three dimensions, let $Q$ be its orthogonal projection onto a plane, let $g$ be the area centroid of $Q$, and let $z$ be the projected volume centroid of $P$. Then

\[
                   3z-2g\in Q .
\]

Equivalently, $z$ lies in the copy of $Q$ scaled by $1/3$ about $g$. One cannot decrease that factor uniformly. For the solid over the square $[0,1]^2$ between heights $0$ and $1-x$, one has $g=(1/2,1/2)$ and $z=(1/3,1/2)$. The point $3z-2g=(0,1/2)$ is on the outline. Myroshnychenko, Tatarko and Yaskin studied a related sharp estimate in which the centroid displacement is normalized by the directional width. [Their paper on centroids and projections](https://arxiv.org/abs/2212.14456)

For a planar convex body $Q$, a nonnegative concave function $f$ on it, and a nonnegative affine function $x$ on it, write $E$ for the uniform area average. We claim that
\[
 E[xf]\ \ge\ \frac23 E[x]E[f].
\]
A counterexample would admit a number $c$ between $3E[xf]/(2E[f])$ and $E[x]$. Then $x-c$ and $f(2c/3-x)$ have strictly positive integrals. Lemma 2.1 of Kannan, Lovász and Simonovits applies to two lower semicontinuous integrable functions on the plane with strictly positive integrals. First shrink $Q$ slightly about an interior point to preserve the two strict margins. On this smaller body the two test functions are continuous. For each function use its minimum with zero on the boundary and extend by zero outside. These extensions are lower semicontinuous and their integrals are unchanged. The lemma gives a segment preserving both strict signs for a nonnegative affine density $\ell$, the first power in dimension two. Intersect the segment with the smaller body. A segment supported on its boundary cannot give either strict positive integral, and changing the two endpoints does not affect a nontrivial segment integral. A one-point localization or a constant value of $x$ on the segment cannot satisfy both strict tests. [Kannan, Lovász and Simonovits, localization lemma](https://www.renyi.hu/~miki/KannanLovSimIso.pdf)

Take $x$ increasing from $a$ to $b$ on the segment. Concavity and $f(b)\ge0$ imply that $f(x)/(b-x)$ is nondecreasing on $[a,b)$. For the measure with density $(b-x)\ell$, two nondecreasing functions have nonnegative covariance. Thus the mean of $x$ against $f\ell$ is at least its mean against $(b-x)\ell$. On $[0,1]$, writing $u=\ell(1)/\ell(0)$, the latter mean divided by the mean against $\ell$ is
\[
 \frac{3(1+u)^2}{2(2+u)(1+2u)}
 =\frac23+\frac{(u-1)^2}{6(2+u)(1+2u)} .
\]
An endpoint with $\ell(0)=0$ follows by a limit. Rescaling to $[a,b]$ with $a\ge0$ preserves the lower factor $2/3$. The resulting inequality between the two means contradicts their strict bounds on opposite sides of $2c/3$. For the projection of $P$, take $f$ to be the length of the fiber, a nonnegative concave function. Then $E[xf]/E[f]=x(z)$ and $E[x]=x(g)$. Applying the inequality to each nonnegative affine supporting function gives $x(3z-2g)\ge0$ for every such function and proves the inclusion.

## From two layers to a planar path

Translate the projection of the volume centroid to the origin. Every strictly unstable corner $x$ of $Q$ lifts to at least one strictly unstable corner of $P$. For a lift on either layer, its centered vertical coordinate times the vertical displacement to any other vertex is nonpositive. The horizontal dot product is strictly negative for every other projected point. If another vertex has the same projected point, it belongs to the opposite layer and the vertical product is strictly negative. Distinct strict outline peaks therefore lift to distinct strict solid peaks. A farthest vertex of $Q$ is always strictly unstable, so the planar peak is unique.

At every other true corner one of the two incident edge directions has nonnegative radial derivative. Both cannot, since their positive span contains the direction toward the interior origin. Along the selected edge the squared radius increases strictly to its other endpoint. Consequently the chosen edges form a path directed toward the unique peak. The omitted rim edge has negative inward derivatives at both ends and an interior perpendicular foot $F$ of distance $r$. Splitting this edge at $F$ gives two radially increasing arms ending at the peak, whose radius is $R$.

The support inequality $-Q/3\subseteq Q$ follows from the volume centroid. In any direction, triangulate $P$ by coning its faces from a minimum-height vertex. Each tetrahedron has centroid height at most one quarter of the sum of that minimum and three times the maximum, so the zero mean gives the inequality in each horizontal direction. For a unit vector $u$ toward the peak, the boundary on $-u$ has radius at least $R/3$. Its increasing arc to $Ru$ meets the line through $F$. The radius there is at most $3r$ by the support inequality for the stable edge on the positive or negative ray. Thus $R/r\le9$.

## Exact exclusion of eight- and nine-corner outlines

Label the path $x_0,\ldots,x_{n-1}$ and denote the peak index by $h$. Path reversal leaves four choices when $n=8$, and five when $n=9$. Any smaller outline gives the same weak constraints by repeating the peak until there are eight labeled points. The intervening triangles and rim edges have zero area, the fan identities persist, and a repeated path step satisfies the required weak inequality with equality.

Write $p=-2g$ for the point supplied by the projection theorem, and let $G$ be the Gram matrix of the $n$ vertices, $F$ and $p$. Normalize $R=1$. The proof uses $G$ and positive semidefinite multiples of it. For an octagon, the multipliers are the eight normalized areas $\rho_i$ of triangles from the origin to the rim edges, 56 normalized triangle areas $T_{ijk}$ on the eight vertices, 48 edge slacks $\rho_i-T_{i,i+1,j}/4$, and eight convex coefficients expressing $p$ in the outline. For nine corners the corresponding counts are 9, 84, 63 and 9. All triangle areas are divided by the outline area. Indices on a rim edge are cyclic. The edge slack is nonnegative because $-x_j/3$ is on the inner side of its support. Every listed multiplier is at most one.

The triangles in a fan sum to the whole area, and the vector centroid formula is
\[
             3p+2\sum_{T\ {\rm in\ a\ fan}} T\sum_{x_i\in T}x_i=0 .
\]
For $i<j$, the oriented quantity $\det(x_i,x_j)/(2\,\mathrm{area}(Q))$ is the sum of the rim triangle areas from $i$ to $j$ minus the polygon area closed by the chord from $j$ to $i$. This expresses every such determinant linearly in the area weights. The checker includes both triangle-area expansions and the planar alternating vector identity $\det(x_i,x_j)x_k+\det(x_j,x_k)x_i+\det(x_k,x_i)x_j=0$.

Path edges give $x_i\cdot x_j\ge |x_i|^2$ toward the peak. For vertices separated by $d$ path edges with common ancestor $w$, one also has $x_i\cdot x_j\ge-|x_w|^2\cos^{d+1}(\pi/(d+1))$. For a negative dot product let $\theta$ be their unsigned angle. The two chains bound the product of endpoint radii by $|x_w|^2$ times the product of the $d$ step cosines. Their angles sum to at least $\theta$. Concavity of $\log\cos$ bounds the negated dot product by $|x_w|^2(-\cos\theta)\cos^d(\theta/d)$, whose maximum occurs at $\theta=d\pi/(d+1)$. For $d=1$ the single edge already gives a nonnegative dot product. The verifier checks outward rational bounds on these constants. It also uses the stable foot, the two support inequalities of its edge, $R/r\le9$, and $|p|\le R$.

Each certificate is a linear combination of the moment equations and the nonnegative inequalities. The checker rebuilds that combination and verifies a positive definite integer matrix on every weighted block after rounding the off-diagonal halves and padding the diagonal. All normalized vector norms are at most one. Consequently the cost of a padding of size $s$ is at most $(n+2)s$ per block, and each half-entry rounded down costs at most one unit per block. The returned error numerators are $3630,3630,3630,3509$ for the octagon and $6142,6640,5976,5810,6308$ for nine corners. Each is strictly smaller than the norm denominator $10^{10}$, proving infeasibility. The nine proofs check 1,314 positive definite matrices.

## The edge bound for reflection symmetry

For a solid invariant under reflection in a plane, the mirror section equals the orthogonal projection because a point and its reflection have their midpoint on the mirror in the solid. The section has only one radial maximum about the volume centroid. Indeed each planar equilibrium lifts to a spatial equilibrium. A strict planar maximum on a transverse edge could lift to a spatial saddle, but the equilibrium index identity gives zero saddles when there is just one stable and one unstable equilibrium, and nondegeneracy excludes a boundary contact on the exposed face. The unique farthest corner is fixed by reflection. Thus the planar certificates above apply to the mirror section. This uses the centroid of the solid as the reference point. [Mirror-section argument](mirror-seven-sides.md)

Let $k$ be the number of true section sides. The combinatorial mirror inequality for a convex three-dimensional polyhedron is $E\ge 2k-2+\lceil2k/3\rceil$. The outline theorem gives $k\ge10$, whence $E\ge18+7=25$. Thus a qualifying solid with fewer than 25 edges cannot have a plane of reflection. A half-turn about an axis obeys the separate rotational bound. [Mirror incidence inequality and rotational bounds](symmetry-twenty.md)

## Five applications with a hexagonal layer

Suppose the two layers are a true hexagon $H$ and a parallelogram $B$, with three parallelogram side faces joining three distinct edges of $B$ to edges of $H$. After projection, each joined pair consists of equal parallel edge vectors. Orienting both polygons counterclockwise gives the same direction: the parallel supporting lines on the two layers have the same outward horizontal normal. Of the three vectors from $B$, two are $u,-u$ and the third is $v$.

A convex polygon containing $u,-u$ as full edge vectors in cyclic order is the Minkowski sum of the segment $[0,u]$ and the polygon given by deleting those two vectors from its directed edge list. This follows from the ordered-edge rule for Minkowski addition, which merges edge vectors in angular order. Thus, up to translations, $H=K+[0,u]$ for a quadrilateral $K$, and $B=[0,v]+[0,u]$. The outline is the Minkowski sum of $[0,u]$ with the convex hull of $K$ and a translated copy of $[0,v]$. That hull has at most six vertices, and adding a segment increases the number by at most two. The outline has at most eight corners. **Every such uniform solid has at least two strictly unstable corners.**

In the seventeen-edge atlas the five marked layouts $(235,3),(236,3),(446,3),(501,5),(533,6)$ satisfy these hypotheses when every nontriangular face except the indicated hexagon is centrally symmetric. The four remaining corners are coplanar at a single height parallel to that hexagon. To check this, assign zero height to the hexagon, impose the opposite-corner sum equality on every parallelogram, and solve the resulting linear equations. The solution space is one-dimensional with constant nonzero height on the other four corners. The face cycles then supply the opposite parallelogram layer and three matching lateral faces. These exclusions are conditional on the indicated face symmetries. [Complete atlas of face symmetries](seventeen-edge-central-faces.md)

Extract the archive and run **python -B -S check_prismatoid_outline.py**. The checker uses Python's standard library. [Proof data and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/prismatoid-ten-corner-outline.zip)
