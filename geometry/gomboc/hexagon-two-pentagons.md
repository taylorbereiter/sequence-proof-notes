# Two seventeen-edge layouts with a hexagon and two pentagons

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Computational preprint. External mathematical review is pending.

A convex polyhedron of uniform density is *mono-monostatic* if it has exactly one stable resting face and one unstable balancing corner. Throughout this result all equilibria are nondegenerate. **Two entire layouts, catalogued as 225 and 485, cannot be mono-monostatic.** Changing their edge lengths, face angles or proportions preserves this exclusion as long as the same faces and edges meet. [Complete proof for both layouts](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-symmetric-four-six-caps.zip)

## Recognizing the two layouts

Among convex polyhedra with ten corners and seventeen edges, fourteen layouts consist of one hexagon, two pentagons and six triangles. The three polygonal faces form a belt. Removing them leaves two groups of triangles, called caps, with triangles connected through shared edges. Exactly two layouts satisfy both of the following conditions.

- The two caps have four and six distinct corners.
- Some permutation of the corners other than the identity preserves which corners, edges and faces meet.

In each layout the four-corner cap consists of two triangles and the six-corner cap consists of four. The larger cap distinguishes the layouts. In 225 its four triangles make a chain, each sharing an edge with the next. In 485 one central triangle shares one edge with each of the other three. The theorem covers realizations with unequal lengths and angles, including ones with no geometric symmetry.

## What the proof checks

The verifier reconstructs all 633 ten-corner, seventeen-edge layouts. For each of the two selected layouts, complementary spanning trees encode necessary conditions for an unstable corner and a stable face about the volume centroid. The archive includes the exact proofs that reduce the possible tree shapes, then verifies the remaining geometric contradictions using integer arithmetic.

| Layout | Spanning trees | Rooted assignments after earlier exclusions | Stable-face choices across those assignments | Integer matrix checks for the layout |
|---|---:|---:|---:|---:|
| 225 | 4,557 | 1,402 | 3,840 | 35,337 |
| 485 | 4,810 | 1,646 | 4,254 | 44,722 |

The two layouts use 1,322 distinct local proof files. Extract the 54,010,408-byte archive and run `python -B -S e17dual_bound_shape_check.py`. Its SHA-256 is `62525de47b835388f41d89946eb9854c9f7be204a257da50379e2ea2d3b6e25e`. [Download the proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-symmetric-four-six-caps.zip)

A separate proof for layout 485 uses the earlier tree exclusions and checks a larger set of 8,290 rooted assignments and 26,958 stable-face choices. Its 3,774 proof files require 199,615 integer matrix checks in addition to shared prerequisites. Its SHA-256 is `b14d6d718c244e97e998f9625dec497d00a5c73b3bb123de98e75fa6291a18c1`. [Download the separate layout 485 proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagonal-485-exclusion.zip)
