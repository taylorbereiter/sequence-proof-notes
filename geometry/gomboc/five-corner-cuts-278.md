# All single cuts removing at most five corners of the 278-edge solid

Research directed by Taylor Bereiter. Mathematical development and computational verification by OpenAI Codex. December 3, 2026. Computational preprint awaiting external review.

**Theorem.** Let P be the specified homogeneous 278-edge polyhedron. Intersect it with any closed halfspace that removes at most five original vertices. If the remainder is three-dimensional and has fewer than 278 true edges, it has at least two strictly stable faces or at least two strictly unstable corners relative to its own uniform volume centroid.

The input has 152 vertices, 278 edges and 128 faces. With a plane exactly through an old vertex, that vertex counts as retained. A face is a maximal planar facet. The theorem includes cuts through entire old edges and cuts of arbitrarily small positive volume. The statement is specific to this input and one cut.

## Exhausting the cutting planes

Let H denote the strictly removed vertices, Z those on the cutting plane, and K the strictly retained vertices. A nonempty H induces a connected subgraph. Each nonmaximal vertex of a convex polyhedron has a neighboring vertex with larger value of the cutting functional, and the vertices at its maximum form a connected face. The same ascent argument starting at a vertex of Z gives a neighbor in H.

With nonempty H and K, a cut creates one facet and one vertex for each edge joining H to K. Every vertex of Z remains extreme. An old facet disappears precisely when it meets H but has no vertex in K. If there are c crossed edges and f disappearing facets, Euler's formula gives the new edge count as 278 + 1 − |H| + c − f. A cut removing zero vertices leaves P intact. A halfspace with no strictly retained vertex has no three-dimensional remainder.

For each connected H the checker enumerates Z of size at most two in its neighboring vertices. When Z contains at least three vertices, any three determine the plane since three distinct extreme vertices cannot be collinear. A second implementation checks every one of the 573,800 original vertex triples. It reconstructs the pinned cuts, all realizable continuous families and their 4,699 generating-ray occurrences.

| Strictly removed vertices | Connected sets H considered | Isolated edge-saving cuts through at least three vertices | Continuous edge-saving sign families |
|---:|---:|---:|---:|
| 1 | 152 | 69 | 0 |
| 2 | 278 | 144 | 102 |
| 3 | 812 | 255 | 271 |
| 4 | 3,051 | 379 | 566 |
| 5 | 12,914 | 521 | 1,021 |
| **Total** | **17,207** | **1,368** | **1,960** |

For fixed H and Z, a cutting functional is a four-component row of affine coefficients, defined up to positive scaling. Its closed sign inequalities define a pointed polyhedral cone. At an extreme ray at least three independent old vertex evaluations vanish. If some vertex has positive height, every zero vertex either belongs to H or has a strictly positive neighbor in H. If no vertex has positive height, a generating plane with three incidences supports an old facet containing H and Z. These cases give all candidate rays. The cone has the required strict signs exactly when its ray sum has them.

With at least one fixed zero vertex the cone has dimension at most three, so combinations of at most three generating rays cover it. There are exactly three families with no fixed zero vertex. Each removes five vertices and leaves 277 edges. For each of these four-dimensional cones, a positive affine cross-section is a convex three-dimensional polytope. The checker triangulates the facets away from one chosen vertex, then joins those triangles to that vertex. To divide a simplex further it replaces one edge by its exact midpoint and checks both pieces. Closed arithmetic enclosures bound the whole relative interior. A change of incidence on a boundary receives its own enumerated sign pattern when it saves edges.

## Recomputing the uniform center of mass

Choose an anchor O in the cutting plane and in P. Use an old vertex of Z when available. Otherwise join the means of the strictly retained and strictly removed original vertices and take the intersection with the cutting plane. For a fixed family each edge-intersection coordinate and each moving-anchor coordinate is a ratio of linear forms in the cutting row, with denominator of fixed sign. Over a simplex each is bounded by its defined vertex values. This follows by taking the convex combination with weights proportional to the denominators. If a crossing denominator vanishes at a boundary ray, its numerator there also vanishes. For the anchor, a zero denominator would require all original vertices to lie on one plane.

Triangulate each original face and cone its triangles to O. If triangle abc has only a on the removed side, the removed corner piece occupies the fraction tu of tetrahedron Oabc, where t and u are the crossing parameters measured from a toward b and c. Four times the centroid of this piece equals O + 3a + t(b−a) + u(c−a). With two removed corners use the complementary triangle at the retained corner. The oriented original tetrahedron has six-volume given by the scalar product of a−O with (b−a) × (c−a), affine in O. Subtract the resulting cap volume and first moment from those of P. The checker encloses every arithmetic operation by outward rounding on a grid of spacing 2⁻⁸⁸. The independently rebuilt sample hulls also recover the same cap volume and first moment by direct integration.

## Certifying extra equilibria

For stable faces the checker bounds the perpendicular foot of the mass center against every boundary of the face. For unstable vertices it bounds the derivative of squared distance from the mass center along each incident edge. Two strict certificates of one type suffice.

Some families admit more than one possible location for an extra equilibrium. Draw a directed edge whenever the interval bounds allow a nonnegative outward derivative. Every actual such edge belongs to this graph. If an actual edge is nonnegative at its start, squared distance is strictly larger at its other end, by strict convexity along that segment. In a terminal strongly connected component of the enclosing graph, an actual farthest vertex therefore has strictly negative derivative along every incident edge. Two distinct terminal components guarantee two strict peaks. The same argument on the polar formed about the new centroid certifies stable faces of the original. The code uses signed comparisons with positive denominators cleared. No inference depends on a guessed equilibrium count at an interior sample.

## Reproduction and provenance

Extract the archive to an empty writable directory and run `python -B -S replay.py` with standard Python 3.11 or later and assertions enabled. It derives the census twice, checks exact mass and contacts on representative independently constructed hulls, and replays all 3,328 sign patterns. A floating-point distance only chooses which simplex edge to bisect. All coverage, sign and exclusion decisions use integer or rational arithmetic. The three fully free families give 27 and 22, 42 and 47, and 46 and 58 stable and unstable equilibria respectively at the three independently checked samples. These sample counts are distinct from the theorem over their continuous ranges. [Download the proof and exact coordinates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-corner-cuts-278.zip)

The input file SHA-256 is `3817f46e497b424963db652aec2b7f21fd04c96520a8a9417a5ae73e5942c4b7`. Its construction descends from Tancredi Schettini Gherardini's MIT-licensed polyhedron. The original source license is included. [Project's 278-edge construction and its independent checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip) · [Upstream source at the pinned revision](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)
