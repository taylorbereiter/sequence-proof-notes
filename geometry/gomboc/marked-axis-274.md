# An explicit 274-edge polyhedron has at least two strictly stable faces under every stretch along its marked axis

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2, 2026. External mathematical review is pending.

**Theorem.** The supplied homogeneous polyhedron has 274 edges. Stretch it by any positive factor in the direction perpendicular to both its farthest-corner radius and the normal of its closest face, leaving the perpendicular plane fixed. At least two faces of every resulting solid are strictly stable resting positions about its own volume centroid. The exact calculation covers 432 open intervals of stretch parameters and all 431 transition values. The family preserves one marked stable face and one marked unstable corner throughout. A 274-edge Gömböc of a different shape remains possible.

The input is the reverse 24/67 construction from the radial-repair archive, descended from Tancredi Schettini Gherardini’s explicit polyhedron. The small refit changes eighteen rational corner positions. It keeps 132 corners fixed, including four affinely independent ones. [Input and provenance](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-radial-repair-barriers.zip)

The near miss starts with two strictly stable faces, one unstable corner and one saddle edge. Stable face 107 is a triangle. Each of its three corners can move while retaining its incidence with the larger, fixed polygonal walls. We moved 18 nearby or compensating corners using 36 simultaneous displacements, adjusting all affected triangular walls and integrating the uniform volume centroid after each change. The search kept the original uphill routes for the other contacts and sought a route across the edge to face 123. The normalized derivative on the excess face improved from about −0.051009 to −0.050682.

In a second test, moving both endpoints of that edge out of their original polygonal walls opened two diagonals. This kept the edge count below the 278-edge upper bound and permitted two more displacement parameters.

| Rational endpoint | Faces | Edges | Corners | Strictly stable | Strictly unstable | Saddles |
|---|---:|---:|---:|---:|---:|---:|
| Fixed face incidence | 126 | 274 | 150 | 2 | 1 | 1 |
| Two extra diagonals | 128 | 276 | 150 | 6 | 1 | 5 |

Both rational endpoints passed the boundary-based and all-pairs equilibrium checks. The numerical margin improvement preserved the original contact counts. The two-diagonal opening introduced four further stable faces.

## A full affine family on the first new shape

At the true volume centroid, let v be the farthest corner and q the centered polar point of the nearest supporting face. Set n = v × q, N = nnᵀ/(nᵀn). For t > 0 use the metric M(t) = I + (t−1)N. This changes squared distances in the n direction by the factor t. Since Nv = Nq = 0, v and q retain their comparisons in the primal and inverse metric respectively. Any new extrema may coexist with the preserved features.

Every directed corner comparison is affine in t. After multiplying by t, the polar comparisons are affine as well, since M(t)⁻¹ = I + (1/t−1)N. Thus every strict stable face or unstable corner has a single open interval of metric parameters, possibly empty or unbounded. Intersecting the strict half-lines at every feature and sorting their endpoints gives 431 distinct transition values. Exact integer comparisons give at least two strictly stable faces on all 432 open intervals and at all 431 transitions. No metric in this specific family produces a Gömböc. Other metrics and shape changes remain open.

The two-diagonal 276-edge example was an unsuccessful construction trial. The verified 278-edge upper bound stands.

## Replaying the result

The archive includes the original and refitted rational halfspaces, the rejected 276-edge trial, both endpoint verifiers and the full parameter check. Its SHA-256 is `2f8a3c24380c3efd14c84bd676f02e5df93916ff51b65183c30bc4397dcfe171`. [Download coordinates, code and exact counts](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-274-marked-axis-family.zip)

In the extracted archive, run `python -B multiwall-pilot-replay.py` with Python 3, NumPy and SciPy installed and assertions enabled. Integer halfspace lists specify both endpoints. The first verifier checks a complete facet boundary using exact support-plane comparisons. The second independently clips all pairs of planes to reconstruct the edges and checks the physical equilibrium conditions. The full-family verifier integrates the centroid using rational tetrahedra and tests all positive values of the parameter, including the transition points themselves. Stored counts are compared to the recomputed values.
