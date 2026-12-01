# Seventeen edges require a nontriangular face without central symmetry

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational research note awaiting external mathematical review.

**A homogeneous convex polyhedron with exactly one stable face, one unstable corner and nondegenerate equilibria needs at least eighteen edges if rotating each nontriangular face by 180 degrees about some point in its plane preserves that face.** Each face may have a different center of rotation.

The proof gives a geometric classification independent of balance and density. **Among the 633 possible face layouts of convex polyhedra with ten vertices and seventeen edges, exactly three admit this central symmetry on all their nontriangular faces.** The examples below use affine images of the integer-coordinate realizations in the proof archive. An invertible affine transformation preserves central symmetry and the face layout.

![Three verified convex polyhedra. Layouts 104 and 105 have two hexagons and one parallelogram each; layout 188 has an octagon and two parallelograms. The remaining faces are triangles.](three-central-face-layouts.png)

## The complete classification

A centrally symmetric polygon has an even number of vertices. In 534 of the 633 layouts, a face with an odd number of sides greater than three immediately excludes the stated symmetry. Exactly 99 layouts remain.

| Face sizes on the remaining layouts | Layouts | Layouts admitting all the stated symmetries |
|---|---:|---|
| Two triangles and seven quadrilaterals | 14 | None |
| Four triangles, four quadrilaterals and one hexagon | 73 | None |
| Six triangles, one quadrilateral and two hexagons | 9 | 104 and 105 |
| Six triangles, two quadrilaterals and one octagon | 3 | 188 |

For each of the other 96 layouts the checker produces a contradiction using exact integer determinants. For each of the three listed layouts it verifies a ten-point integer example, enumerates every supporting plane through three noncollinear vertices, checks the cyclic order on each resulting polygon and verifies that every opposite vertex pair of each nontriangular face has the same midpoint.

The earlier lower bound is seventeen edges, and a qualifying seventeen-edge solid must have ten corners and nine faces. The three surviving layouts already have independent complete equilibrium exclusions. Together these results give the eighteen-edge bound under the stated face-symmetry hypothesis. [General seventeen-edge lower bound](seventeen-edges.pdf) · [Nine-vertex seventeen-edge exclusion](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-complete.zip) · [Layout 104](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-104-exclusion.zip) · [Layout 105](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-105-exclusion.zip) · [Layout 188](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-octagonal-187-188-exclusion.zip)

## Allowing one exception

If at most one nontriangular face may lack central symmetry, the same method leaves **at most 39 of the 633 layouts**. Intersecting those 39 with the independently proved large-face, two-hexagon and layout 514 exclusions leaves **at most 22 layouts** for a homogeneous equilibrium candidate. The certificates give necessary conditions. This study establishes realizability of all three layouts only in the preceding zero-exception classification. [Previously excluded equilibrium families and proof links](small-face-seventeen.md)

One consequence holds without any equilibrium condition. Every convex polyhedron whose nine faces consist of three triangles, five quadrilaterals and one pentagon has a quadrilateral that is not a parallelogram. The pentagon already needs the one exception; the 103 possible layouts all contradict central symmetry of the five remaining quadrilateral faces.

## The certificate

If a polygon has $2k$ corners $x_0,\ldots,x_{2k-1}$ in cyclic order, its central-symmetry equations say that $x_j+x_{j+k}$ is constant. Choose vertex zero of the solid as coordinate origin. Exact elimination gives a basis for all scalar solutions of the imposed equations. Writing the basis values at a vertex as $p_v$, any true three-dimensional realization would be $x_v=L p_v$ for some common linear map $L$.

For a cyclic face and consecutive corners $a,b,c$, the signed determinant of $x_b-x_a,x_c-x_a,x_v-x_a$ vanishes on the rest of that face. Each off-face vertex has the same strict sign after orienting all faces consistently. Each determinant is linear in the three-column minors of $L$, by expansion of the determinant of a matrix product. A positive integer combination of strict determinants plus an integer combination of zero determinants cannot vanish. The listed certificates show that every coefficient of $L$'s minors in precisely such a sum is zero. Thus the indicated realizations are impossible.

With one permitted exception, the checker enumerates 747 possible choices of a face on layouts with at most one odd nontriangular face. It verifies 697 strict determinant contradictions. The other 50 choices belong to the 39 layouts in the conditional bound.

Extract the archive and run **python -B -S check_central_face_classification.py**. The verifier generates the complete 633-type atlas, checks the exact certificates and reconstructs all three explicit solids. No third-party software is required. [Download the classification proof, integer examples and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-central-face-classification.zip)
