# Testing two 17-edge layouts with a common signed-volume proof

[Download the integer certificates, full census, and two independent checks of the excluded layouts](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-diagonal-layouts-145-284.zip)

Research directed by Taylor Bereiter. Mathematical development and internal computational verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

Of 56,518 live assignments, the exact certificates rule out 596 on 136 layouts. The updated census contains 55,922 assignments on 508 layouts. Newly exhausted physical layouts are [145, 284]. For layout 145, 0 of 35 assignments remain. For layout 284, 0 of 38 remain.

A layout specifies which faces, edges and corners meet. A marked assignment further specifies a rooted tree of genuine edges along which the radial distance can increase toward the proposed sole unstable corner, and a proposed stable face. The source ledger covers convex polyhedra with ten corners, seventeen edges, uniform density, one stable equilibrium and one unstable equilibrium about the volume centroid. Excluding every assignment of a layout rules out every physical realization of that incidence pattern as a candidate under these hypotheses. The overall minimum-edge problem remains open.

### Scope chosen before discovery

Rank the 510 input layouts by the number of remaining assignments, breaking ties by layout ID. Layouts 145 and 284 come first, with 35 and 38 assignments on 26 and 28 physical rooted trees respectively. Layout 145 has three triangular faces, five quadrilaterals and one pentagon. Layout 284 has five triangles, two quadrilaterals, one pentagon and one hexagon.

Layout 145 admits 95 distinct pairs of added diagonals on its physical labels. Layout 284 admits 131. The search enumerates both insertion orders, giving 190 and 262 labeled surface records. For each marked ascent tree we consider every 17-edge physical graph obtained by erasing two non-tree edges in such a refinement. Greedy selection prioritizes as-yet-uncovered target assignments, then extra live assignments in the original atlas. The 51 selected families prospectively cover 596 input assignments on 136 layouts. The result above counts the union after verification. A family certificate permits every choice of resting face on its physically compatible coarsenings.

### Why an intact polygon gives strict signs

Take the intersection of the edge masks of all compatible three-connected physical coarsenings of a fixed rooted refinement. If every boundary edge of a polygon in the refinement belongs to that intersection, the polygon is a whole true facet in every such coarsening. Indeed, the physical faces are the connected regions obtained by removing diagonals. A merger involving our polygon would have to pass through one of its boundary edges. Because every corner is an actual extreme point, any three distinct vertices on that face are noncollinear. The supporting facet plane strictly separates every corner outside that face from its exterior. Its oriented four-corner volume with any three corners of the polygon and any fourth corner outside has strictly determined sign. For a polygon that can merge, the same initial support signs are weak.

We propagate these facts with the alternating five-point affine dependence and the three-term Grassmann–Plücker relation. Their only use is to retain determinant signs that hold in every physical realization in the case. Positivity of the resulting volume weights supplies semidefinite matrix inequalities. Adding diagonals leaves the actual convex solid and its volume centroid unchanged. Oriented volumes vanishing across a removed diagonal are allowed. Common necessary constraints include ascent-tree comparisons, the centroid equation in a tetrahedral partition, disjoint simple-corner deletions when used, the known size bounds and the vertex-mean displacement bound. [Underlying model and its earlier single-root proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-shared-root-families.zip)

The packet contains 51 certificates, including complete proofs on 51 of the 51 selected two-diagonal rooted surfaces. They bind to 627 distinct physical graphs with labeled ascent trees and peaks in the original atlas. Both pivot orders pass on 8,297 positive matrices. The largest integer residual is 784,858,962 against the common denominator 10,000,000,000. Timed native searches consumed a combined 26.4 worker CPU minutes. The independent graph-only replay agrees on every excluded assignment.

In these selected systems the intact-facet rule produced the same weak volume signs as the earlier link rule after propagation. The exclusion comes from selecting shared refinements and checking their signed-volume systems.

### Reproduction

Extract the archive into a new directory. Run the following commands using standard Python. They independently verify the target ordering, the prospective selection, the signed geometry and exact arithmetic with the full remaining ledger, and the edge-graph bindings, respectively.

    python -I -B -S choose.py
    python -I -B -S route.py
    python -I -B -S check_layout.py
    python -I -B -S graph_check.py

The main checker reconstructs each coarsened face map via its vertex rotations, identifies every atlas relabeling, and checks for each certificate that its required edge mask is precisely the intersection of eligible physical masks. For each certificate the standard-library verifier rebuilds all signed linear equalities and inequalities, checks multiplier signs and residuals and tests each positive matrix in two integer pivot orders. The separate graph verifier directly matches adjacency, with no rotation system, face walker or planar canonicalizer. Three-connected planar graphs have unique spherical embeddings up to reflection, so this second matching correctly recovers the face incidences. In the residual ledger each row specifies an ascent-tree edge mask, the peak vertex and a bit mask of stable faces. The full sorted four-tuple digest is in summary.json. The starting residual ledger is supplied verbatim and matched by SHA-256 against the preceding shared-parent round.
