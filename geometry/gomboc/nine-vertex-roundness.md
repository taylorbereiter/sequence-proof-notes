# A nine-vertex polyhedron with one unstable corner cannot be close to round

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. External mathematical review is pending.

**Theorem.** Let a full-dimensional convex three-polyhedron with nine vertices have a unique strictly unstable vertex relative to an interior reference point. Let $r$ and $R$ be the radii of the largest inscribed and smallest enclosing balls centered at that point. Then

$$\frac Rr\ >\ \sec^7(\pi/7)\ >\ 2.075.$$

In particular, a homogeneous seventeen-edge polyhedron in the nondegenerate prize class must satisfy $2.075<R/r<20.5$ about its volume centroid. The previous lower bounds on face and vertex counts leave either nine vertices or nine faces. In the latter case the polar about the centroid has nine vertices, one unstable vertex corresponding to the stable face, and the same radius ratio. The theorem requires only interiority of the reference point. [Upper radius bound](seventeen-edge-radius-20-5.md) · [Base facts on polarity and paths](fan-volume.tex)

## Radial growth on a path

Put the reference point at zero, and write $a$ for the farthest vertex. It is strictly unstable because $a\cdot v<\|a\|^2$ for every other vertex $v$. Begin at $-ra/R$, a point of the polyhedron, and follow a polygonal path to $a$ through vertices along segments of nondecreasing radius. For the first step select a vertex $v$ with $x\cdot v\ge\|x\|^2$, which exists by expressing the starting point $x$ as a convex combination of vertices. If $x$ is itself a vertex, begin there and omit this step. At any vertex other than $a$ there is another vertex with the same weak shadow inequality, since otherwise this vertex would be strictly unstable. Every nonzero step strictly increases the endpoint radius, so the path terminates and the $n$ segment endpoints are distinct vertices, with $n\le9$.

If a segment turns through an angle $t$ about zero, its endpoint-to-start radius ratio is at least $\sec t$. Its directions follow the shorter great-circle arc. Let $L$ be the total angular length of the path on the unit sphere. The start and end directions are antipodes, so $L\ge\pi$. Concavity of log cosine gives

$$\kappa=R/r\ \ge\ \sec^n(L/n).$$

For fixed $L$ the right side decreases with increasing $n$ wherever the segment-angle bounds are feasible, by convexity of log secant and its value zero at zero. Thus $n\le7$ gives the stated bound.

## The angular cost of leaving a plane

If two points on an equator are separated by angle $\alpha\in[0,\pi]$, a spherical path between them visiting a point at absolute latitude at least $\beta\in[0,\pi/2]$ has length at least

$$ f(\alpha)=2\arccos(\cos\beta\cos(\alpha/2)). $$

To verify this, write $c$ for the cosine of the absolute latitude actually reached. A longitude displacement of $s$ from an equatorial endpoint has spherical distance $g(s)=\arccos(c\cos s)$ to the visited point. Its two circular longitude distances have sum at least $\alpha$, so monotonicity lets us reduce them to $s,t\ge0$ with $s+t=\alpha$. The sum $g(s)+g(t)$ is minimized at equality. Indeed $g'(s)=c\sin s/\sqrt{1-c^2\cos^2s}$ increases with $\sin s$, and $s\le t$, $s+t\le\pi$ imply $\sin s\le\sin t$. The polar latitudes and the equatorial case follow directly or by continuity. Evaluating at $s=t=\alpha/2$ and using $c\le\cos\beta$ gives the bound. For later use $f$ is increasing and convex on $[0,\pi]$, since $g''(s)=c(1-c^2)\cos s/(1-c^2\cos^2s)^{3/2}$ is nonnegative on $[0,\pi/2]$.

## Count the vertices the path can miss

The path of directions crosses the great circle perpendicular to $a$ at some $p$. Let $b$ be a unit normal to the plane containing $a,p$. Now take the great circle in this plane as the equator for measuring latitude. The path from its start to $p$ and the path from $p$ to its end each have equatorial endpoints at separation $\pi/2$.

Since the centered $r$-ball lies inside the polyhedron, there are distinct vertices with $b$-projections at least $r$ and at most $-r$. Their radii are at most $R$, so their directions have signed latitudes at least $\beta=\arcsin(1/\kappa)$ and at most $-\beta$.

* If $n=8$, the path includes at least eight of the nine vertices and therefore visits at least one of these two. The subpath containing this excursion costs at least $f(\pi/2)$ and the other costs at least $\pi/2$.
* If $n=9$, it visits both. If they fall on different subpaths the total cost is at least $2f(\pi/2)$. If they fall on the same subpath, choose an equatorial crossing between the two visits. Its equatorial distances to the two ends of that subpath sum to at least $\pi/2$. Convexity and monotonicity of $f$ give a combined cost of at least $2f(\pi/4)$ there and another $\pi/2$ on the other subpath.

Suppose $\kappa\le\sec^7(\pi/7)<2.076$. Then $f(\pi/2)>1.804$ and $f(\pi/4)>1.24$. In the eight-segment case $\sec^8((\pi/2+1.804)/8)>2.076$. In the nine-segment cases both $\sec^9(2(1.804)/9)>2.076$ and $\sec^9((\pi/2+2(1.24))/9)>2.076$. Each contradicts the radial growth inequality. The decimal constants in these comparisons are rationals. [Exact scalar checks](check_nine_vertex_roundness.py)

Finally equality at $\kappa=\sec^7(\pi/7)$ is impossible. If the starting point $-ra/R$ is interior, choose the first vertex with strictly positive radial derivative there. This is possible by taking the largest projection in that direction, and makes the product inequality strict. If the start is on the boundary, any supporting plane there must support the inscribed ball there as well, so the plane is unique. The start is thus inside a facet, and the directions from it to two of that facet’s vertices can be chosen noncollinear. Either chosen vertex is an admissible first step with zero initial radial derivative. Each completed path, if equality held, would have exactly seven steps turning $\pi/7$ each, following a shortest great semicircle between the antipodes. The two choices determine different planes through the antipodal axis. The six nonterminal vertices along each of the two paths lie off that axis, so the two sets are disjoint. Including the common terminal vertex would require at least 13 vertices.

For a seventeen-edge prize candidate, let $a$ be its unstable corner measured from its centroid and let $q$ be the outward normal at the stable face scaled so that its supporting plane is $q\cdot x=1$. The inequality $q\cdot a\le1$ gives $\cos\angle(a,q)\le1/\kappa<1/2.075$. This also applies when the corner lies off the stable face.

## A barrier to approximating the quartic construction

For any vertex count $V$ the first path argument gives $\kappa\ge\sec^V(\pi/V)$ for a polyhedron with one strictly unstable vertex. Applying it also to the polar of a prize-class solid gives the same inequality with the number of faces $F$. Since these bounds decrease with their integer exponent, a solid with $\kappa<1.0446$ must have at least 114 vertices and 114 faces: already $\sec^{113}(\pi/113)>1.0446$. Euler's formula then requires **at least 226 edges**.

This bound applies to every sufficiently close mono-monostatic polyhedral approximation of our smooth quartic. Its horizontal slices are those of the sphere of radius $R_0=\sqrt{11+1/196}$ translated horizontally by vectors of length $1/14$. Its centroid lies at horizontal distance $\delta/14$ from the sphere center, with

$$0<\delta=1-3\big((1+1/R_0^2)\arctan(R_0)/R_0-1/R_0^2\big)<1/80.$$

The displacement of any boundary point relative to this centroid from its corresponding original sphere point has norm at most $(1+1/80)/14$. The ratio of the outer to the inner radius is consequently less than $1.0446$. The bounds on $\delta$ and the angular estimate are reproduced by the rational checker above, with positivity of $\delta$ proved in the original quartic paper. Both centered radii vary continuously under Hausdorff convergence of full-dimensional convex bodies with their volume centroids. Thus a direct approximation converging to this particular quartic eventually obeys the 226-edge bound. Searching for a smaller polyhedral Gömböc requires allowing enough change in shape to escape this neighborhood. [Quartic and centroid formula](quartic.pdf)
