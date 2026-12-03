# Adding material above two adjacent triangles of the 274-edge core

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex, 3 December 2026. The specified core descends from Tancredi Schettini Gherardini's construction. Its attribution and license accompany the input. External mathematical review is pending.

**Theorem.** On the specified 274-edge uniformly filled polyhedron there are 49 unordered pairs of triangular faces sharing a true edge. Let a new point lie strictly beyond both faces of any one pair and on or inside every other supporting plane. The enlarged convex hull has at least two strictly stable resting faces at its true uniform volume centroid.

For an apex strictly inside the other supporting halfspaces, the expansion removes the old hinge and creates four edges to the new apex. It gives a 277-edge hull. Allowing equality on the other supporting planes can merge faces. The theorem covers those placements as well. It rules out this construction starting from the specified core. The verified upper bound for the prize stays at 278.

### The apex region and the material it adds

For each pair, reverse the two supporting inequalities and retain the rest. This closed intersection contains every allowed apex. The checker first finds four positively spanning normals among the selected inequalities to certify boundedness. It intersects triples of supporting planes and rejects points outside the selected constraints. Whenever a candidate vertex violates another supporting inequality it adds that inequality and repeats. When every surviving vertex satisfies the full list, their convex hull is the full closed intersection. The 49 intersections have five or six vertices each. Exact clipping of every pair of original supporting planes reconstructs the 274-edge graph used to enumerate the adjacent triangle pairs.

Write M for six times the core volume and g for its centroid. The material added consists of two tetrahedra sharing a boundary triangle through the old hinge and the common new apex p. Their interiors are disjoint since rays from p first hitting the relative interiors of the two visible faces are distinct. Write hᵢ(p) for six times the added volume above triangle i and sᵢ for the sum of its three corner vectors. The functions hᵢ are affine and nonnegative in the pocket. Write T=M+h₁+h₂. The new centroid g′ satisfies

$$Tg'=Mg+\tfrac14\sum_{i=1}^2h_i(p)(s_i+p).$$

For a stationary face with plane n·x=b, the projected point from g′ is g′+n(b−n·g′)/|n|². Its strict inclusion in the old polygon follows by testing the supporting inequality of every neighboring face. Thus each side gives an affine test f(g′)>0. Since T>0, each can be tested as a quadratic polynomial Tf(g′) in the apex. On **47 of the 49 pairs**, the Bernstein coefficients over convex combinations of all pocket vertices already certify two stationary faces. A strict foot in an original polygon remains strict when the containing facet enlarges.

### The two remaining pairs

The residual pairs have face labels (19,125) and (50,125). Face 0 stays strictly stable throughout both. Four triangles connect the outer boundary of each visible pair to the new apex. For one such triangle, use its cyclic winding to compute its normal N. Its projection test for edge u→v is

$$N\cdot[(Tu-Tg')\times(v-u)]>0.$$

The positive factor T clears the centroid denominator. Its numerator has total degree at most four in p. Strict positivity on all three sides suffices to put the foot inside the triangle. Every such side triangle is part of a supporting face on a genuine two-visible-face placement. For instance, a supporting normal for it is a nonnegative combination of the old normals of the visible and the retaining facets that meet along its old base edge. Its plane contains a base endpoint strictly off face 0, as checked directly. A strict interior foot therefore supplies a stable facet distinct from face 0 even if coplanar pieces merge.

The checker covers each pocket with tetrahedra formed by a chosen pocket vertex and supporting triangles on opposite boundary facets. It includes all noncollinear triples on each such facet, so a facet with more than three vertices can give overlapping cells. All nine starting tetrahedra are included. Exact rational interpolation with outward-rounded sample values bounds the quadratic and quartic Bernstein coefficients. The program bisects simplex edges until strict positivity holds on an entire closed cell, using integer arithmetic in every subdivision. Of the 28,580 terminal cells, 13,614 certify two stationary faces. The other 14,966 certify face 0 and one new triangle.

### Physical checks

For each residual pair the checker places the apex at the average of its pocket vertices. It then rebuilds the convex hull from exact integer planes, independently integrates its mass and first moments by tetrahedra, and compares them with the formula above. Both hulls have 151 vertices, 277 edges and 128 faces. The (19,125) control has 34 stable positions, 63 saddles and 31 unstable positions. The (50,125) control has 33 stable positions, 62 saddles and 31 unstable positions. The archive includes exact contact reports from two earlier full-hull checkers.

From the extracted directory run `python -B -S replay.py` using Python 3.10 or later. Only the standard library is required. [Certificate, code and inputs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-adjacent-triangle-expansions-274.zip) · [Single-visible-face theorem on the same core](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-single-face-expansions-274.zip)
