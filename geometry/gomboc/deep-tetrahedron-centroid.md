# The three deepest corners surround the ray opposite the root

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Preprint awaiting external review.

Suppose a homogeneous convex three-dimensional polyhedron has ten vertices with a rooted tree of depth four. Each arrow from a child $y$ to its parent $x$ satisfies $y\cdot(x-y)\ge0$ in coordinates centered at the volume centroid. Suppose its depth counts, starting at depth zero, are $(1,2,2,2,3)$. Write $p$ for the root and $a,b,c$ for the three vertices at depth four. Then $abc$ is a genuine triangular facet, and

$$
\frac{\mathrm{Vol}([p,a,b,c])}{\mathrm{Vol}(P)}>\frac{284}{483}>\frac{37}{64}.
$$

The volume centroid lies strictly inside this tetrahedron. Each of its four barycentric coordinates there exceeds $1/200$. The ray through the centroid in direction $-p$ exits the entire polyhedron in the relative interior of $abc$. This statement allows any number of faces and stable equilibria, and even allows parent links between nonadjacent corners. Among the 46 ten-corner rooted shapes remaining after the unrestricted centroid classification, the only shape of maximum depth four has exactly these depth counts. [Ten-corner classification](primal-coupled-673.md) · [Earlier tetrahedron bound](five-corner-shadow-steps.md)

For a corner $z$ at depth $d$, the angular chain estimate gives $-p\cdot z/|p|^2\le\cos^{d+1}(\pi/(d+1))$. To see this for a positive opposite projection, multiply the $d$ contraction factors $|y|/|x|\le\cos\angle(x,y)$ by the cosine of the final angle from $z$ to $-p$. All angles lie in $[0,\pi/2)$ and sum to at least $\pi$. Concavity of $\log\cos$ bounds their product by the displayed quantity. For depths one through three the caps are at most $1/4$. At depth four the exact cap is $(11+5\sqrt5)/64<1733/5000$. Set $q=1733/5000$.

Triangulate the boundary and cone it to $p$. The tetrahedra have disjoint interiors and fill the solid. Let $m$ be the volume fraction of $[p,a,b,c]$, counted as zero if its base is absent. Each tetrahedron with base other than $abc$ has sum of its three opposite projections at most $2q+1/4$. The three projections on $abc$ sum to less than $3q$. The tetrahedral volume-centroid identity gives a weighted mean of one for these sums. Since $2q+1/4<1$, the triple must occur, and

$$
1<3qm+(2q+1/4)(1-m),\qquad m>\frac{3/4-2q}{q-1/4}=\frac{284}{483}.
$$

This holds for every triangulation. Had $abc$ belonged to a face with a fourth corner, a triangulation from that corner would omit $abc$. Hence its base is a true triangle of the polyhedron.

Grünbaum's centroid inequality states that each halfspace bounded by a plane through the centroid of a three-dimensional convex body contains at least $27/64$ of its volume. Thus either halfspace contains at most $37/64$. If the centroid were outside or on the boundary of the tetrahedron, such a halfspace could contain the entire tetrahedron, contradicting the strict volume bound. [Grünbaum, *Partitions of mass-distributions and of convex bodies by hyperplanes*, Theorem 2](https://doi.org/10.2140/pjm.1960.10.1257)

Write $u$ for any barycentric coordinate of the centroid inside the tetrahedron. The plane through the centroid parallel to its opposite face cuts off a tetrahedron at the associated vertex with fraction $(1-u)^3$ of the original tetrahedron's volume. If $u\le1/200$, that cap would occupy more than $(284/483)(199/200)^3>37/64$ of the solid, which the same halfspace bound forbids. The line from $p$ through an interior point of $[p,a,b,c]$ exits it through the relative interior of $abc$. Its plane supports the whole polyhedron, proving the claim about the ray. [Check all rational bounds](check_deep_tetrahedron.py)
