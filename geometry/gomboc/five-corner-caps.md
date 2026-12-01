# A hexagon and two pentagons rule out two five-corner triangular caps

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 2026. Computational preprint. External mathematical review is pending.

Suppose a convex solid of uniform density has ten corners, seventeen edges, a hexagonal face, two pentagonal faces and six triangular faces. Its three larger faces form a belt. Remove them from the list of faces, and group the triangles on each side by shared edges. **If both groups have five distinct corners, the solid cannot have just one stable resting face and one unstable balancing corner with all equilibria nondegenerate.**

The checker regenerates all 633 ten-corner layouts with seventeen edges. Fourteen have these face sizes. Exactly four of them have two five-corner caps. The proof checks every remaining rooted vertex and face tree for each of those four layouts.

| Atlas layout | Rooted corner assignments | Choices including stable face | Integer matrix checks |
|---:|---:|---:|---:|
| 38 | 1,093 | 3,329 | 60,161 |
| 42 | 1,460 | 4,064 | 38,996 |
| 47 | 1,430 | 3,924 | 72,923 |
| 101 | 1,382 | 3,820 | 31,170 |
| **Total** | **5,365** | **15,137** | **203,250** |

The proof contains 3,096 distinct local certificates in addition to its shared prerequisites. The new whole-layout exclusions are 38 and 47. The four- and six-corner split was excluded in an earlier release. [Four- and six-corner proof](four-six-corner-caps.md)

Extract the 108,404,891-byte archive and run `python -B -S e17dual_bound_shape_check.py` with assertions enabled. Its SHA-256 is `2ca2f66c2245eaceb9a8cdce398599669191ac1cee3008ce33263dfa27259f79`. [Full proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-two-five-corner-caps.zip)
