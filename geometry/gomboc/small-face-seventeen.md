# Where a seventeen-edge example could still occur

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. These are computational research results awaiting external review.

Any qualifying 17-edge solid must have ten vertices and nine faces. The nine-vertex branch was previously excluded, and the ten-vertex atlas has 633 face patterns. Complete exclusions cover all 30 patterns with a seven-sided face and all three with an eight-sided face. Eight is the largest face in this atlas. Eight further excluded patterns have smaller faces, numbered 101, 104, 105, 106, 149, 153, 306 and 554. This leaves **592 patterns**. Every one of them has at most six edges at each vertex and at most six sides on each face. A qualifying realization would also have to be asymmetric. [Nine-vertex proof](seventeen-edges.pdf) · [Map 101 replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-101-exclusion.zip) · [Map 306 replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-306-exclusion.zip) · [Degree and facet exclusions](README.md) · [Symmetry proof](symmetry-twenty.md)

| Triangles | Quadrilaterals | Pentagons | Hexagons | Remaining patterns |
|---:|---:|---:|---:|---:|
| 6 | 1 | 0 | 2 | 5 |
| 6 | 0 | 2 | 1 | 13 |
| 2 | 7 | 0 | 0 | 14 |
| 5 | 1 | 3 | 0 | 64 |
| 4 | 4 | 0 | 1 | 72 |
| 3 | 5 | 1 | 0 | 103 |
| 5 | 2 | 1 | 1 | 123 |
| 4 | 3 | 2 | 0 | 198 |

Five two-hexagon entries remain, numbered 103, 122, 123, 157 and 161. The exact check for map 104 covers all 4,624 spanning trees and checks 187,704 positive definite integer matrices. The check for map 105 covers all 4,599 spanning trees and checks 186,725 such matrices. The map 106 proof covers 4,594 spanning trees and 339,979 positive definite integer matrix checks. [Complete map 104 replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-104-exclusion.zip) · [Complete map 105 replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-105-exclusion.zip) · [Complete map 106 replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-106-exclusion.zip)

In all eight original patterns, the two hexagons cover every vertex. The two hexagons must share an edge, since twelve vertex incidences fit on ten distinct vertices and different facets can share at most an edge. Their union therefore contains every vertex. The original eight types can therefore share geometric tests. In particular, an edge connects the two corners maximally distant from the opposite covering face, with at least one such edge if there are ties. The two normalized centroid depths sum to strictly between one half and three quarters. [Prior covering-face theorem](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/covering-facets-extreme-edge.zip)

There are also 22 atlas cases where two faces cover every corner and meet in just one corner. Sixteen are covered by a pentagon and a hexagon, and six by a quadrilateral and a heptagon. Rational coordinates and an exact checker classify 1,023 simultaneous strict height orderings across those 22 types. A separate certificate combines face normals, volume weights and inertia to exclude all nine possible stable faces for one assignment in map 101. [Covering faces with one common corner](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-one-corner-covering-facets.zip) · [Origin cones and inertia](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/joint-origin-cones-and-inertia.zip)

To recompute the table, extract `e17dual_setup.json` from the map 124 archive and run `python -B -S check_small_face_census.py e17dual_setup.json`. The counter checks each edge occurs on exactly two faces and verifies the claimed face overlaps. The exclusion proofs are separate from this counting step. [Counter](check_small_face_census.py) · [Atlas and map 124 certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-124-exclusion.zip)

For a convex hexagon with no parallel edges, the possible signs of all changes in height above its six neighboring faces form exactly 26 labeled tables. There are 87 when parallel sides are included. For a pentagon the corresponding counts are 11 and 31. Pairing two edge directions yields simultaneous inequalities at several adjacent faces. On three specific rooted placements the checker replays both branches of this split. [Sign classifications and rational realizations](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/convex-facet-height-sign-tables.zip) Â· [Reciprocal height proof and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/facet-edge-height-reciprocity.zip)
