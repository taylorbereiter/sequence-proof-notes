# Reflecting an uphill path in the plane of a wall

The standalone computational proof contains the case list and exact checker. Its SHA-256 is `e18efdab6b763376cf487d9af0fb64ce664fee2497c3d7093753ad5fdd703cad`. [Download the replay archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-reflected-uphill-paths.zip)

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Stand a uniformly filled convex polyhedron on its unique stable face with the volume centroid at the origin. Scale its centered inradius to one and let the unit vector \(u\) point toward the resting face. Its plane has equation \(u\cdot x=1\). Write \(-A\) for the least value of \(u\cdot x\), and write \(R\) for the circumradius in these units. For a nondegenerate 17-edge candidate, the earlier standing-height theorem gives \(A>7/3\).

Suppose \(v=x_0,x_1,\ldots,x_d=p\) is a physical path of weak uphill steps, with \(x_i\cdot(x_{i+1}-x_i)\ge0\). Let \(v\) be a highest vertex, so \(u\cdot v=-A\). The sum of the squared step lengths is at most \(|p|^2-|v|^2\). Cauchy's inequality gives \(|p-v|^2\le d(|p|^2-|v|^2)\). Expanding and collecting coefficients gives

\[
  |w|\le |p|,\qquad w=(1+1/d)v-p/d.
\]

If \(p\) lies on the resting plane, taking the scalar product with \(-u\) gives \(|p|\ge A+(A+1)/d\).

Now assume the two endpoints belong to one other wall \(F\) with perpendicular foot \(f\). The point \(w\) lies in its affine plane. Reflection about \(f\) in that plane preserves distance from the volume centroid, since \((w-f)\cdot f=0\). Consequently

\[
 |p|\ge |2f-w|\ge 2u\cdot f+(1+1/d)A+(u\cdot p)/d.
\]

Suppose the polar vertex \(q_F\) corresponding to this wall points directly to the stable polar vertex \(u\) in the canonical tree. The polar ascent comparison gives \(q_F\cdot u\ge |q_F|^2\), so \(u\cdot f\ge1\) for \(f=q_F/|q_F|^2\). If the physical ancestor \(p\) lies on the base, then \(R\ge2+A+(A+1)/d\). Intermediate physical vertices may leave the wall. For one, two and three steps this yields \(R>23/3\), \(R>6\) and \(R>49/9\), respectively. Rescaling replaces \(R\) by \(R/r\). Reflecting \(v\) itself gives the additional single-vertex inequality \(|v|\ge A+2\) whenever its wall is such a child.

## The ten-corner, nine-face census

The seven-plus-one polar tree has a seven-edge branch and a single-edge branch from the stable polar vertex. The previously verified highest-contact theorem exhausts the possible physical top vertices. A candidate outside the resting rim must be on wall 7, on wall 6, or on wall 5 with the following property: every triangulation of its cyclic polar polygon contains a triangle of type 235, 245 or 345. The respective lower bounds for \(A\) used here are \(7/3\), \(64/27\) when 7 is absent, and \(29/10\) when both 6 and 7 are absent. The previous two-assignment theorem removes two specific marks from the 61,590 census. This leaves 29,474 marks in this branch and 61,588 across all branches.

The checker examines every remaining possible top before counting a mark. Every possible top belongs to a direct polar child wall on 4,933 marks across 434 layouts. On 1,055 marks across 277 layouts every possible top has a one-step physical parent in the base and on a common child wall. The corresponding counts for a base ancestor within two or three steps on a common child wall are 2,662 across 411 layouts and 2,756 across 421 layouts. The groups are nested with respect to the allowed path length. The reported radius bounds are necessary conditions across every realization of each mark.

## Ten exact assignment exclusions

For each native certificate we use the true highest vertex \(v\), a tetrahedralization from it, the centroid pyramids on the physical surface, and uniform-density centroid balance. In the code, original circumradius is one, physical corners are \(X_i\), and the nine polar vectors \(Q_h\) are scaled by \(2/41\), so \(X_i\cdot Q_h=2/41\) at incidences. The earlier bound \(R/r<41/2\) makes all 19 vectors have norm at most one. For any valid lower bound \(a\) on \(A\), impose \(41X_v\cdot Q_s\le-2a\) and \((X_i-X_v)\cdot Q_s\ge0\) for every physical vertex. These are valid on each copy of their common Gram matrix weighted by a nonnegative tetrahedral volume fraction. The base-ancestor inequality supplies a lower bound for \(|Q_s|\), since \(|X_p|\le1\).

The enhanced certificates also retain joint lower bounds from the reflection argument. A bound \(|X_i|\ge b r\) in circumradius units is equivalent to \(|X_i||Q_s|\ge 2b/41\). Both norms are at most one, so each squared norm is at least \(4b^2/1681\). For any positive rational \(t\), arithmetic–geometric mean also gives \(t^2|X_i|^2+|Q_s|^2\ge(4/41)bt\). These constraints are applied to the top, a base parent on a shared child wall, and the ordinary base ancestors for the applicable values of \(b\). The source does not assume every layout has an ancestor satisfying the stronger shared-wall condition.

The roof constraints use the published overhead sets and projected-area lower bound. In each surface triangle the stored origin-pyramid mass weights its entire Gram matrix. At a wall sharing an edge with a second facet, the area mean of the latter plane's nonnegative slack over the entire former facet is bounded by the earlier area-centroid bound. The previously checked physical/polar model retains the incidence and support rows, both ascent trees, the tagged tetrahedralization, facet masses, and centroid/opposition rows. Each receipt supplies integer coefficients for a contradiction using these necessary conditions. The verifier recomputes the labeled full systems and checks every positive matrix twice by exact integer elimination in opposite index orders. Every mark in `excluded.json.gz` loses all its possible top vertices. The receipts remove ten full marked assignments on nine layouts, leaving 61,578 on 514 layouts. The number of edges of a smallest qualifying polyhedron remains between 17 and 278.

Run `python -B -S replay.py` in the extracted directory. `summary.json` contains all exact counts and sorted tuple hashes. `radius-classes.json.gz` lists the necessary-condition groups. `excluded.json.gz` stores only the ten complete exclusions in the standard physical native mask format. `remaining.json.gz` is the authenticated input of 61,590 before the two previous exclusions explicitly applied by the checker. The run requires only the Python standard library.

The earlier domain, height and flux results are available in the project. [Seven-arm highest-contact theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/75c598301bbba49df1ca7f2bb4a4f26856c48e31/geometry/gomboc/seven-arm-highest-contact.md) · [The preceding two exclusions](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/two-highest-assignment-exclusions.md) · [Standing support ratio](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/stable-face-support-width.md) · [Prefix support heights](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/double-width-at-seventeen.md) · [Overhead sets and flux](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/overhead-facets.md) · [Opposition and weighted joint Gram matrices](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/assigned-face-nearest-points.md)
