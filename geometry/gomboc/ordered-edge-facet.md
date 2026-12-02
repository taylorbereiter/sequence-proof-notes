# Which edge can join the two farthest corners with an uphill step?

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

The proof, integer examples, complete atlas input and checker are available together. Archive SHA-256 `addfeb90f6f8270a19c1489a2bfe4b018e30be6634c8eea1b0c2dd206e4122d8`. [Download the self-contained replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ordered-edge-criterion.zip)

**Theorem.** Let $AB$ be an ordered edge of a full-dimensional bounded convex polyhedron in three dimensions. Some projective image of this polyhedron has $A$ strictly farthest from its uniform volume centroid, $B$ strictly second-farthest, and a strictly positive radial derivative from $B$ toward $A$, **if and only if some facet contains neither endpoint**. The image can be chosen with exactly two strictly unstable corners. The choice of order on the edge is arbitrary. The criterion depends only on the face incidences and works within the projective class of any starting realization.

A projective image here comes from an invertible projective transformation with positive denominator throughout the solid. Each image is filled uniformly and uses its own volume centroid. Write $x_V=V-g$ for a corner measured from that centroid. The sign of the radial derivative from $B$ toward $A$ is the sign of $x_B\cdot(A-B)$.

## The obstruction

Suppose every facet contains $A$ or $B$. Decompose the solid into tetrahedra by coning from $A$ onto the facets missing $A$. Each of those facets contains $B$, so triangulate it by a fan from $B$. Every resulting tetrahedron has $A$ and $B$ as two of its four vertices. Weighting its centroid formula by its fraction of the volume gives

$$
x_A+x_B=-\sum_{V\notin\{A,B\}}c_V x_V,\qquad c_V\ge0,\quad \sum_V c_V=2.
$$

If $B$ is second-farthest, the triangle inequality gives $|x_A+x_B|\le2|x_B|$. If $A$ is strictly farther and the derivative at $B$ toward $A$ is even weakly nonnegative, then $x_A\cdot x_B\ge |x_B|^2$ and

$$
|x_A+x_B|^2\ge |x_A|^2+3|x_B|^2>4|x_B|^2.
$$

Thus this incidence pattern rules out even a zero initial derivative. A tetrahedron supplies an example.

## Construction from a disjoint facet

Suppose $F$ is a facet disjoint from $AB$. Choose nonnegative affine support functions $u,v$ that vanish on $F$ and on $AB$ respectively. For $v$, take the sum of the slacks of the two facets incident to the edge. Complete $u,v$ with affine functions $l_1,l_2$ to a basis of the four-dimensional space of affine functions. For $t>0$ use the projective change

$$
Y_t(x)=\frac{(t l_1(x),\,t l_2(x),\,u(x))}{u(x)+t v(x)}.
$$

The denominator is positive everywhere because the two zero sets on the polyhedron are disjoint. On $F$ this maps onto the same nondegenerate polygon at height zero for every $t$. Its transverse coordinates are $(l_1/v,l_2/v)$, an invertible projective chart on the plane of $F$. All vertices outside $F$ tend to $(0,0,1)$ as $t$ decreases to zero. The hulls therefore converge to the full-dimensional pyramid over that polygon. Their volume centroids converge to the pyramid centroid, whose height is $1/4$. Continuity follows, for example, by integrating on a fixed vertex triangulation and taking limits of its volumes and first moments.

For sufficiently small positive $t$, the centroid height is below $1/2$. Exactly $A$ and $B$ lie at height one. Tilt the height functional slightly toward $A$ over $B$. The finite gap from all the other vertices and the strict centroid bound ensure that the two highest centered heights are positive and exceed the absolute centered heights of every other corner. The tilt can be generic, with all heights distinct and no corner at the height of the centroid.

Stretch the solid by a sufficiently large finite factor along the tilted height direction. Squared distances divided by the squared stretch factor converge to squared centered heights, so $A$ and $B$ attain the required strict ranking. The corresponding scaled derivative at $B$ tends to its positive centered height times the positive height gain to $A$.

The highest and lowest vertices are strictly unstable after sufficient stretch. At every other vertex above centroid height there is an adjacent vertex of greater height. Otherwise the linear height functional would attain its global maximum there, since the incident edges generate the tangent cone. Below centroid height, use a neighbor of lesser height. In both cases the scaled radial derivative toward the chosen neighbor has a strictly positive limit. There are finitely many vertices, giving one finite stretch that enforces all these signs. Thus this construction has exactly two strictly unstable corners.

## The radius ranking alone

Every edge of every such polyhedron can be made to join the two farthest corners in a prescribed strict order if only the distance ranking is required. Choose an interior origin $o$ and a nonnegative affine function $s$ exposing the edge. The projective image $(x-o)/(\epsilon+s(x))$ has only the two chosen endpoints diverging as $\epsilon$ decreases to zero. Since their two original vectors from $o$ are linearly independent, a linear functional can give the transformed endpoints heights $2M,-M$ with $M=1/\epsilon$. All other vertex heights stay in a bounded interval $[-C,C]$.

For $M>2C$, coning a triangulated boundary from the upper endpoint shows that the centroid height is at least $(M-2C)/4$. Each tetrahedron contains the upper endpoint, and at most one of its three other heights can be $-M$. Coning from the lower endpoint gives the upper bound $(M+2C)/4$. The two endpoints then have the greatest absolute centered heights, in the desired order. A sufficiently large finite stretch along this functional gives the strict Euclidean ranking.

## Consequence for the seventeen-edge search

A three-dimensional polyhedron with $f$ facets has exactly $f+2-\deg(A)-\deg(B)$ facets disjoint from an edge $AB$. Each endpoint is incident to as many facets as it has edges, and the two endpoints share exactly two facets. The checker verifies a positive count for **all 9,333 edges across the 549 layouts** in the published atlas cutoff. Consequently all **18,666 ordered edges** can meet the local ranking and strict uphill requirements. An exclusion of a whole layout must use additional information about the other corners, the stable faces, or the global geometry.

The integer examples realize both orders of edge 5–7 on projective images of the same layout-166 specimen from the shared eight-vertex core. On the original specimen, neither order is possible under any affine transformation. The new examples recompute the true uniform centroid, preserve every labeled physical facet, and each has two strictly unstable corners. The edge bound for a Gömböc remains open. [Fixed-coordinate comparison and input archive](disjoint-ear-products.md)

Run `python -B -S ordered-edge-facet.py gomboc-disjoint-ear-products.zip ordered-edge-facet-examples.json` using the standard Python library. The checker reconstructs the displayed integer shapes, verifies every support plane, and tests the rankings and derivatives with rational arithmetic. [Checker](ordered-edge-facet.py) · [Exact coordinates](ordered-edge-facet-examples.json) · [Frozen atlas input](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-disjoint-ear-products.zip)
