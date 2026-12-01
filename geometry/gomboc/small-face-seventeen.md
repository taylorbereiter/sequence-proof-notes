# Where a seventeen-edge example could still occur

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. These are computational research results awaiting external review.

Any qualifying 17-edge solid must have ten vertices and nine faces. The nine-vertex branch was previously excluded, and the ten-vertex atlas has 633 face patterns. Complete exclusions cover all 30 patterns with a seven-sided face and all three with an eight-sided face. Eight is the largest face in this atlas. Three further excluded patterns without a large face are 149, 153 and 554. This leaves **597 patterns**. Every one of them has at most six edges at each vertex and at most six sides on each face. A qualifying realization would also have to be asymmetric. [Nine-vertex proof](seventeen-edges.pdf) · [Degree and facet exclusions](README.md) · [Symmetry proof](symmetry-twenty.md)

| Triangles | Quadrilaterals | Pentagons | Hexagons | Remaining patterns |
|---:|---:|---:|---:|---:|
| 6 | 1 | 0 | 2 | 8 |
| 6 | 0 | 2 | 1 | 14 |
| 2 | 7 | 0 | 0 | 14 |
| 5 | 1 | 3 | 0 | 64 |
| 4 | 4 | 0 | 1 | 72 |
| 3 | 5 | 1 | 0 | 103 |
| 5 | 2 | 1 | 1 | 124 |
| 4 | 3 | 2 | 0 | 198 |

The two-hexagon case reduces to eight atlas entries, numbered 103, 104, 105, 106, 122, 123, 157 and 161. The two hexagons must share an edge, since twelve vertex incidences fit on ten distinct vertices and different facets can share at most an edge. Their union therefore contains every vertex. This makes the eight types candidates for the same geometric test. In particular, an edge connects the two corners maximally distant from the opposite covering face, with at least one such edge if there are ties. The two normalized centroid depths sum to strictly between one half and three quarters. [Prior covering-face theorem](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/covering-facets-extreme-edge.zip)

To recompute the table, extract `e17dual_setup.json` from the map 124 archive and run `python -B -S check_small_face_census.py e17dual_setup.json`. The counter checks each edge occurs on exactly two faces and verifies the claimed face overlaps. The exclusion proofs are separate from this counting step. [Counter](check_small_face_census.py) · [Atlas and map 124 certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-heptagonal-124-exclusion.zip)
