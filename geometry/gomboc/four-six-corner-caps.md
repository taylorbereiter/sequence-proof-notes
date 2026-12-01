# A hexagon and two pentagons rule out triangular caps with four and six corners

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Computational preprint. External mathematical review is pending.

Consider a convex solid of uniform density with ten corners, seventeen edges, one hexagonal face, two pentagonal faces and six triangular faces. Its three large faces form a belt. The triangles on either side form two groups, where triangles are joined when they share an edge. **If one group contains four distinct corners and the other contains six, the solid cannot have exactly one stable resting face and one unstable balancing corner with all equilibria nondegenerate.**

Exactly fourteen of the 633 possible ten-corner layouts have the prescribed face sizes. Six of them have this four-and-six division. The independent verifier regenerates the layouts, identifies those six, enumerates their choices of rooted vertex and face trees, and checks an integer or rational contradiction in every remaining case.

| Atlas layout | Rooted corner assignments | Choices including stable face | Integer matrix checks |
|---:|---:|---:|---:|
| 81 | 1,203 | 3,415 | 61,307 |
| 102 | 1,286 | 3,593 | 61,606 |
| 155 | 1,217 | 3,509 | 62,974 |
| 224 | 1,386 | 3,740 | 61,859 |
| 225 | 1,402 | 3,840 | 35,523 |
| 485 | 1,646 | 4,254 | 43,212 |
| **Total** | **8,140** | **22,351** | **326,481** |

The proof uses 4,677 distinct local certificate files and includes the earlier exhaustive tree-shape prerequisites. Layouts 81 and 224 are new whole-layout exclusions in this release. The other four had already been excluded in the preceding study. [Earlier seven-layout proof](seven-belt-layouts.md)

The 146,265,660-byte archive has SHA-256 `06b426fa12c0d2bca805f0ae276441d9c916f58928cc48cc7eb325526739a516`. Extract it and run `python -B -S e17dual_bound_shape_check.py` with assertions enabled. [Full proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-complete-four-six-caps.zip)
