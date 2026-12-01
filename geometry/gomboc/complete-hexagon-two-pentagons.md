# A seventeen-edge solid with a hexagon and two pentagons cannot be mono-monostatic

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Computational preprint. External mathematical review is pending.

**No uniform convex polyhedron with ten corners, seventeen edges, a hexagonal face, two pentagonal faces and six triangular faces has precisely one stable resting face and one unstable balancing corner with nondegenerate equilibria.** This covers every choice of coordinates, face angles and edge lengths realizing those face sizes.

Among the 633 possible ten-corner face layouts with seventeen edges, exactly fourteen have this list of face sizes. Their three larger faces meet in a belt. Removing those three faces divides the six triangles into two groups connected by shared edges. The numbers of distinct corners in the groups give the three cases in the table.

| Corners in the two groups | Complete list of excluded layouts | Rooted corner choices | Choices including stable face | Integer matrix checks |
|---|---|---:|---:|---:|
| Three and seven | 75, 121, 159, 238 | 5,725 | 15,029 | 249,421 |
| Four and six | 81, 102, 155, 224, 225, 485 | 8,140 | 22,351 | 326,481 |
| Five and five | 38, 42, 47, 101 | 5,365 | 15,137 | 203,250 |
| **Total** | **14 layouts** | **19,230** | **52,517** | **779,152** |

The checker regenerates the full graph atlas, derives the fourteen layouts and enumerates their complementary rooted vertex and face trees. It first checks the shared prerequisites classifying the possible abstract trees. Across the fourteen layouts, 19,230 rooted vertex assignments and 52,517 choices including the resting face survive the preliminary screens. The verifier checks all of them using 9,928 distinct local certificates and 779,152 integer positive-definiteness tests, in addition to the shared prerequisites.

The new whole-layout exclusions completing the class are 121, 159 and 238. Each realization of each of these and the eleven preceding layouts is excluded. The complete archive includes the proofs for all fourteen, so it can be checked in isolation. [Earlier four- and six-corner proof](four-six-corner-caps.md) · [Earlier two-five-corner proof](five-corner-caps.md)

Extract the archive and run `python -B -S e17dual_bound_shape_check.py` with assertions enabled. [Complete proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-hexagon-two-pentagons-exclusion.zip)

The archive contains 310,355,292 bytes and has SHA-256 `7eac3c1d45a60760c76c2fe439b86809763b91b53a6e534a3dce5592348b9292`.
