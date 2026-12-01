# A planar disk test for a three-dimensional balance problem

Research directed by Taylor Bereiter. Proof development, computation and preparation with OpenAI Codex. December 1, 2026. This computer-assisted result awaits external mathematical review.

The test below proves inequalities for the projections of several vertices in one rooted shadow tree. Shared edges of two paths constrain both descendants simultaneously. We apply the same test to a solid about its volume centroid and to the normals of its true facets. The [proof package](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shadow-disk-projections.zip) includes the integer checker and the data for both applications.

## Reduction to the plane

Let $e$ be the unit direction of the root. Scale its norm to one. For every vector $x$ in the tree form the complex number

$$z(x)=x\cdot e+i\|x-(x\cdot e)e\|.$$

This preserves the projection and the norm. By Cauchy–Schwarz the dot product between the two planar representatives is at least the original dot product. Thus a shadow step from child $x$ to parent $p$, meaning $x\cdot p\ge\|x\|^2$, gives $z(x)/z(p)\in D$, where $D$ is the closed disk with diameter $[0,1]$. All physical vectors under consideration are nonzero. Vertices on a rooted path therefore have planar representatives equal to products of disk factors. Allow each edge an independent factor in $D$. Maximizing the negative real part of a weighted sum over this enlarged set gives an upper bound on how far the original vectors can point against the root.

Inscribe a regular $L$-gon in $D$, with $L$ even. Every disk factor can be replaced by a point of the polygon with error at most $(1-\cos(\pi/L))/2\le(22/7)^2/(4L^2)$. Both factors have modulus at most one. A telescoping sum bounds the error in a product on a path of length $d$ by $d$ times that error. For nonnegative weights $w_i$, add the error allowance multiplied by $\sum_i d_i w_i$.

The polygon objective is separately affine in each complex factor, so some maximum uses only polygon vertices. The nonzero vertices have argument $\pi j/L$ and modulus $\cos(\pi j/L)$ for $-L/2<j<L/2$. At incoming angle $\theta$, a vertex with weight $w$ contributes $-w\cos\theta$. Add the best attainable contribution from each child at that same angle. For each child independently, take the maximum over outgoing polygon factors of its subtree value at the rotated angle times the factor's modulus. The zero factor is an available choice. This finite recurrence starts at the leaves. It keeps the shared path to multiple descendants in the calculation only once.

Every cosine in the checker is rounded upward on a grid of one millionth. It uses $333/106<\pi$, the degree-24 even Taylor polynomial on $[0,\pi]$, reflection of the angle, and exact values at multiples of $\pi/2$. The negative cosine is evaluated by shifting the angle by $\pi$. When maximizing after multiplication one can discard all negative alternatives because zero is available. The outward error allowance for the polygon is added separately. The checker uses exact integer arithmetic for all decisive comparisons.

## Application to vertex trees

Cone the triangulated boundary of a homogeneous ten-vertex polyhedron from its unique unstable vertex. In every tetrahedron of positive volume the four vertices are the root and a triangle with three other vertices. Their centroid is their arithmetic mean. If all triangles in this fan have the sum of their three negative root projections strictly below one, every tetrahedron has a positive centroid projection. Their volume-weighted mean then contradicts the location of the solid centroid at zero.

Using $L=128$ supplies thirteen further triangle masks beyond the previous 494 transferable entries. A mask lists boundary triangles for which the common root projection proves the contradiction. Rechecking each of the 633 ten-vertex, seventeen-edge maps with the enlarged list removes a further **92,171** rooted primal/polar pairs. The number remaining in this enumeration falls from 15,409,672 to **15,317,501**. These are labeled tree placements. Several can occur on the same polyhedral map. [Previous transfer catalog, hypotheses and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-labeled-fan-transfer.zip)

## Application to the polar normals

Write $r_i\cdot x\le1$ for the physical facet inequalities with the volume centroid at zero. At root $h$, geometric weights satisfy $r_h+\sum_{i\ne h}w_i r_i=0$, $\sum w_i=3$ and $0\le w_i\le1.1098$. The weights have the explicit form $w_i=3b_i f_h(c_i)$ where $b_i$ is the volume fraction of the centered pyramid over facet $i$, $c_i$ its area centroid and $f_i(x)=1-r_i\cdot x$. [Opposition proof and sharp cap](sharp-polar-coefficients.pdf)

For every true vertex $v$, $f_i(v)\le4$. Indeed, triangulating from $v$ shows that $-v/3$ is a convex combination of points of the polyhedron. If $v$ lies on the root facet, evaluation of the opposition identity gives $\sum_i w_i f_i(v)=4$. All terms for facets through $v$ vanish. It follows that the total weight on facets containing $v$ is at most two.

An adjacent triangular facet $i$ has $w_i\le1$. On its shared edge $f_h$ vanishes, and at the third vertex it is at most four. Hence $w_i\le4b_i$. To see $b_i\le1/4$, let $A$ be the facet area and $V$ the solid volume. Compare the solid's sections above the facet with a cone of base area $A$ and height $T=3V/A$. The solid's height is at most $T$, since it contains the cone from the facet to any farthest point. The square root of its section area is concave by Brunn–Minkowski, while that of the comparison cone is affine on $[0,T]$. They agree at zero, so the excess section area can change sign only from positive to negative before the solid ends. The volumes agree. The first moment about the facet is therefore at most that of the cone, whose centroid height is $T/4$. This gives the asserted fraction.

Finally the depth inequality $\sum w_i c_{d_i}\ge8000$ uses the rational angular bounds from the earlier tree certificate. For a path of length $d$, successive angles have cosines bounding the successive norm ratios. Add the angle from its endpoint to the negative root direction. The sum of these $d+1$ angles is at least $\pi$. For a negative root projection, log-concavity of cosine on $[0,\pi/2)$ bounds its magnitude by $\cos^{d+1}(\pi/(d+1))$. The constants $c_d/8000$ bound these numbers from above.

The simplex $\sum w_i=3$, $0\le w_i\le1.1098$, has 168 vertices. Each has two weights 1.1098 and a third 0.7804. For every such vertex the disk recurrence with $L=64$ supplies an upper bound on the weighted negative projection. The true maximum is a convex function of the weights. Subtract nonnegative multiples of the extra valid inequalities in the form $a\cdot w-b\le0$. If the adjusted upper bound is strictly below one at every corner, convexity gives the same bound on the restricted simplex. At the true weights the opposition identity requires exactly one, a contradiction. The checker tests all corner inequalities with the supplied nonnegative integer multipliers.

This excludes 418 specific oriented polar trees on map 186, 118 on map 187 and 20 on map 188. Each exclusion refers to the given true facet cycles, edge mask and polar root. It excludes a proposed way to reach the sole stable face. It does not eliminate any of those three maps in its entirety.
