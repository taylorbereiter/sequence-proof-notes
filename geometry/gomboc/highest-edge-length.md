# A sharp length bound for the top edge of a uniform solid

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Stand a uniform convex polyhedron on a supporting plane and express heights as fractions of its full height. Write \(\mu\) for the height of its volume centroid. If a segment of length \(L\) lies at the very top, and \(\Omega\) is the orthogonal projection perpendicular to that segment, then

\[
 L\int_\Omega z\,dA\ \le\ (4\mu-1)V,\qquad
 L\ \le\ 3(4\mu-1)\frac{V}{|\Omega|}.
\]

Here \(V\) is the volume and \(V/|\Omega|\) is the mean length of a chord parallel to the top segment, with its position chosen uniformly in the projection. Height \(z\) is well defined on this projection since the segment is horizontal. Both inequalities are sharp.

In the seventeen-edge family whose five upward-facing walls have canonical face-tree parents \((0,1,2,3,4,5,4,0)\), the standing centroid is below \(5/19\) of the full height. Any highest edge is therefore **shorter than \(3/19\) of the mean parallel chord**, or 15.79%. The incidence census leaves a prospective top edge in 4,799 of 8,953 markings. The length bound constrains every realization of each such edge. The more general inequality below also applies when the top is a single corner. This result adds a geometric requirement and gives no new complete layout exclusion. [Standing-height theorem](five-roof-height-interval.md) · [Highest-edge census](five-roof-highest-edges.md)

## Two points at arbitrary heights

Let \(P\) be a full-dimensional convex polytope in dimension \(d\ge2\) with volume \(V\). Fix any affine height \(z\) with minimum zero and maximum one on \(P\). For each \(u\in P\), let \(a_F(u)=|\operatorname{conv}(u,F)|/V\) for each facet \(F\). These nonnegative pyramid volumes sum to one. Write

\[
 D(u,v)=\tfrac12\sum_F |a_F(u)-a_F(v)|.
\]

**Theorem.** For any two points \(u,v\in P\),

\[
 D(u,v)+\min(z(u),z(v))\ \le\ (d+1)\mu.
\]

For distinct points, orient \(e=v-u\) so \(z(u)\le z(v)\), and let \(\Omega\) be the projection onto \(e^\perp\). Then \(D=|e|\,|\Omega|/(dV)\). Writing \(g(y)\) for the height of the *forward* endpoint of the fiber over \(y\in\Omega\), the stronger inequalities are

\[
 (d+1)\mu-z(u)\ \ge\ dD\,\frac{1}{|\Omega|}\int_\Omega g(y)\,dy\ \ge\ D.
\]

In particular, the pyramid-volume distributions from any two points above relative height \(t\) differ in total variation by at most \((d+1)\mu-t\). At the very top of the five-wall family this is strictly below \(1/19\). Thus the apex assigned to a top edge can travel its entire length while changing the total probability assigned to any selection of facets by less than 5.27 percentage points.

**Proof.** Let \(m_F\) be the area-mean height on \(F\). Decompose \(P\) into pyramids from \(u\), allowing zero mass when \(u\in F\), and use the centroid formula for a pyramid. This gives

\[
 (d+1)\mu-z(u)=d\sum_F a_F(u)m_F.
\]

Write \(n_F\) for the outward unit normal. The positive differences \([a_F(u)-a_F(v)]_+\) equal \(|e|/(dV)\) times the projected areas of the forward-facing facets, since \(a_F(u)-a_F(v)=|F|\,n_F\cdot e/(dV)\). Those projected facets cover \(\Omega\) with disjoint relative interiors up to measure-zero boundaries. They preserve the facet mean of an affine function. Summing gives the formula for \(D\). Also \(a_F(u)\ge[a_F(u)-a_F(v)]_+\) and all \(m_F\ge0\), which proves the first inequality for \(g\).

The forward endpoint's longitudinal coordinate is a concave function on \(\Omega\) by convexity of \(P\). Its coefficient in \(z\) is nonnegative, so \(g\) is concave. It is nonnegative and attains one because moving forwards from any highest point along its fiber cannot lower its height. If \(g(y_*)=1\), the set where \(g\ge s\) contains \(s y_*+(1-s)\Omega\). Integrating its \((d-1)\)-dimensional volume for \(0\le s\le1\) gives mean at least \(1/d\). For coincident points the stated bound follows immediately from the pyramid centroid identity. Putting both points at height one proves the top-edge result. ∎

## Equality and verification

Take the hull of the rectangle \([-k,k]\times[-w,w]\) at height zero and the segment \([-l,l]\times\{0\}\) at height \(H>0\), with positive \(k,w,l\). The centroid height divided by \(H\) and the pyramid-volume distance between the two top ends satisfy

\[
 D=\frac{l}{2k+l}=4\mu-1.
\]

Indeed the projected outline perpendicular to the segment is a triangle of area \(wH\), and direct integration of the horizontal sections gives \(V=2wH(2k+l)/3\). The projected centroid has relative height \(1/3\). Equivalently one obtains the formulas by summing three tetrahedral masses and moments. Taking \(k=9\), \(l=1\) gives \(\mu=5/19\) and equality in both length inequalities. These are examples for uniform convex solids in general. They do not establish sharpness within the narrower equilibrium class.

The companion checks five equality cases and 222,345 choices of two corners and a standing face on 549 rational solids. It recomputes tetrahedron volumes, the volume centroid, support incidences, the two apex distributions and the integrated forward height, with integer arithmetic. [Download the standalone checker and coordinates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-high-corner-chords.zip) · [Source of the 549 coordinate controls](support-pair-covariance.md)
