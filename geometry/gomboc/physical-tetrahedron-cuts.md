# Face and volume restrictions from the true center of mass

Research directed by Taylor Bereiter. Proof development and exact computation by OpenAI Codex. December 3, 2026. External mathematical review is pending.

Consider the ten-corner branch of the seventeen-edge Gömböcedron search. Draw a tree in which the nine other corners each take a true uphill edge toward the unstable corner. Suppose this tree is a single path with arms of five and four edges at the unstable corner. **The tips of the arms and the next-to-last corner of the longer arm must form a triangular face. Joining that triangle to the unstable corner encloses more than 1/64 of the body's volume.**

This is an independent, weaker certificate for a known part of this project's results. Our earlier ten-corner theorem proves the same face and a stronger volume bound of more than 1/5 at any edge count, even for uphill comparisons between nonadjacent corners. Another earlier result gives at least 9/16 under an additional hypothesis that puts the corner average close to the center of mass. The six-and-three-arm result below and the layout-specific exclusions use the tetrahedral calculations in this note. [Earlier unconditional theorem](forced-faces-of-three-uphill-trees.md) · [Conditional theorem](centroid-separation.md)

## Proof

Number the unstable corner 0, the long arm 1 through 5 and the short arm 6 through 9, each outward from 0. Let D consist of corners 4, 5 and 9. Triangulate every facet away from 0 arbitrarily and cone its triangles to 0. Give each resulting tetrahedron its fraction of the total volume as weight. For each nonroot corner i, let w(i) be the sum of the weights of the tetrahedra containing i. Then the nine w(i) sum to three, each is between zero and one, and the weighted corner vectors plus the vector at corner 0 sum to zero about the uniform center of mass.

The exact certificate for subset 459 and bound 129/64 proves that w(4) + w(5) + w(9) exceeds 129/64. The contrary inequality supplies a nonnegative slack. Multiplying the corner Gram matrix by the slack, by each w(i), and by each complement 1 minus w(i) gives positive semidefinite matrices. The known tree inequalities, the moment equation and the centered radius bound for seventeen-edge prize bodies constrain these matrices. The archived integer multipliers certify a contradiction with a unit squared radius at the unstable corner. The included verifier constructs each equation, checks the multiplier signs, and verifies the integer matrix pivots and strict residual bound. [Radius bound](seventeen-edge-radius-20-5.md)

Each base triangle contributes at most two to the weighted count unless it is precisely D. If p is the volume fraction with base D, the weighted count is at most 2 + p. Thus p exceeds 1/64 in every such triangulation. If D were not a true triangular facet, each facet containing D could be triangulated from a fourth corner. This would give p equal to zero. Consequently D is a true facet, and p is exactly the volume fraction of the tetrahedron joining it to 0.

## The path with arms of six and three

Number the longer arm 1 through 6 and the shorter arm 7 through 9, outward from the unstable corner 0. Some true face consists of corner 6 and at least two of corners 4, 5 and 9, with no other corners. Thus either three of the four form a triangular wall, or all four form a quadrilateral wall.

To check this, take the scalar product of the vector at 0 with the sum of the four corner vectors of a tetrahedron based at 0. The archive proves that this scalar product is strictly positive for 81 of the 84 possible base triples. The three exceptions are {4,5,6}, {4,6,9} and {5,6,9}. Their signs need not be assumed. For any complete apex fan the weighted sum of these scalar products is zero, so some triangle in each triangulation must be an exception. A facet with a corner outside {4,5,6,9} can be triangulated from that outside corner, avoiding all three exceptions. A facet entirely inside the four-corner set and missing 6 also avoids them. The stated true face must therefore exist.

## Extension to individual layouts

The archive also tests other trees by choosing a physical tetrahedral decomposition. A direction that has positive dot product with every tetrahedron's corner sum contradicts the volume centroid equation. In another test, each base triangle supplies its own true supporting plane. Both use the actual face incidence and allow arbitrary realizations of each layout. The archive gives the tree labels and decomposition witnessing each accepted exclusion. [Exact arithmetic, geometric bindings and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-tetrahedral-halfspaces.zip)
