# A uniform 276-edge polyhedron with the exact center of a successful weighted solid

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. The geometry descends from Tancredi Schettini Gherardini’s MIT-licensed construction. December 3, 2026. Computational preprint awaiting external mathematical review.

Let \(p\) be the center of mass of the previously published 276-edge specimen under its explicit positive affine density. At that point the original specimen has one stable face, no saddle edge and one unstable corner. At uniform density it has 50 stable faces, 114 saddle edges and 66 unstable corners. The original integer halfspaces and rational density are included in the archive. [Original weighted certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-affine-density.zip)

**Theorem.** A convex polyhedron with the same original face incidences has uniform volume centroid exactly \(p\), two strictly stable faces, one strictly saddle edge and one strictly unstable corner. It has 151 corners, 276 edges and 127 faces.

Thus uniform material can attain the target center after changing the surface. One additional face remains a stable resting position. The construction upper bound for one stable face and one unstable corner remains 278. [Exact-target certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-exact-centroid-target.zip)

## The rational precursor and the three remaining coordinates

The precursor in `controls/precursor276.json` was obtained by moving adjacent corners of the original solid inside the planes of their incident polygonal faces while allowing local volume changes. The search recomputed volume centroids and equilibrium comparisons at each step. Two original exact verifiers independently counted two stable faces, one saddle edge and one unstable corner on this rational precursor. All of its equilibrium signs are checked again during the standalone replay. On a different class of changes, separate per-corner volume preservation and nonadjacency impose an obstruction to reaching the same target. [Earlier movement bounds](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-centroid-movement.zip)

Starting from this precursor, move three pairwise nonadjacent vertices along three rational directions, one direction per vertex. The direction of each vertex lies in every incident nontriangular face plane. Triangular faces can tilt with their corners. The exact selector file identifies vertices 90, 128 and 100 in the checker's rational vertex ordering. The solution is specified by a polynomial and an isolating box. The furnished precursor has rational coordinates.

For a polyhedron \(P\), put \(B=6\operatorname{vol}(P)\), write \(g\) for its uniform centroid, and define the target moment \(E=4B(g-p)\). The earlier movement proof triangulates each larger face from a fixed point of its supporting plane and each triangular face using its actual three corners. Each resulting boundary triangle contains at most one of the selected vertices. For the triangles incident to one moved vertex \(v\), write \((v,a,b)\) in outward cyclic order and \(D=\sum a\times b\). Substituting \(v+t d\) in the signed moment formula yields

\[
 E(t_1,t_2,t_3)=E(0)+\sum_{i=1}^3(C_i t_i+Q_i t_i^2).
\]

For the relevant \(v,d,D\), the two coefficients are

\[
 C=(D\cdot d)(v-4p)+(D\cdot v)d+
 \sum_{a,b}[(a\times b)\cdot d](a+b),\qquad Q=(D\cdot d)d .
\]

The independent polynomial routine uses a different triangulation, choosing an original boundary vertex as the anchor of every polygon. It expands the entire first moment as a polynomial in the three scalar coordinates, including every mixed monomial. It recovers exactly the constant and six coefficients above. The proof uses signed tetrahedra in this algebraic identity and certifies physical convexity separately in the final box.

## Existence and equilibrium signs

Use rational Newton steps rounded to a dyadic grid to choose the box center \(t^*\). Let \(A\) be the derivative of \(E\) there. Its determinant is nonzero. The remaining equation for the displacement \(s\) from \(t^*\) is

\[
 s=-A^{-1}E(t^*)-\sum_i A^{-1}Q_i s_i^2 .
\]

Set \(r=2^{-112}\) and \(L=\max_k\sum_i |(A^{-1}Q_i)_k|\). Exact rational comparisons certify \(\lVert A^{-1}E(t^*)\rVert_\infty+Lr^2<r\) and \(2Lr<1\). The displayed map carries the closed radius-\(r\) cube into its interior and is a contraction there. Its unique fixed point has exactly zero target moment. The isolated real solution is algebraic, since its defining equations and isolating inequalities have rational coefficients.

To check the entire box, round the rational vertices at its center and the target pole down on a \(2^{-100}\) grid. Each actual coordinate lies within two grid units of the stored one. The directions have component magnitudes at most one. Every edge-vector error is therefore at most four grid units per component. If all involved vector entries have absolute value at most \(B_0\), including their perturbations, a degree-\(k\) expanded determinant expression with at most 12 signed monomials changes by at most \(48kB_0^{k-1}\) in the corresponding grid units. The verifier checks that every required sign clears this margin.

These tests put all off-face corners behind their supporting planes and check all polygon edge-side signs. They also establish all vertex, facet and edge contacts. A vertex is unstable when every incident edge initially points strictly toward the pole in the radial comparison. A facet is stable when the perpendicular foot falls strictly inside all its sides. A saddle edge has an interior perpendicular foot along its line and both neighboring face feet strictly on their own sides of that edge. Applied at \(p\), these strict tests give the stated counts throughout the box. At the fixed point, \(p\) is the actual uniform centroid.

## Why deleting the nearly flat corner fails

In the rational precursor the unwanted resting face is triangle 59. It and triangle 61 meet at the trivalent tip on polygon 125. Deleting this corner replaces both triangles with the triangle through the three neighbors and gives 274 edges. The replacement triangle still has a strictly interior perpendicular foot from \(p\). At that fixed point the smaller hull still has two stable faces, one saddle edge and one unstable corner. Its own uniform centroid gives 46 stable faces, 102 saddle edges and 58 unstable corners. The checker verifies the surviving corner set and replacement plane directly. These counts concern this specific deletion.

The replay is `python -B -S replay.py` with Python 3.11 or later and the standard library. The checked payload includes all rational inputs, the licenses, and the two previously generated equilibrium reports for each rational comparison body. [Upstream construction history and attribution](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/construction-history.md)
