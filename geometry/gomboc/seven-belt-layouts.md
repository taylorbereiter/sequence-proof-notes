# A hexagon and two pentagons force an asymmetric face layout

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Computational preprint. External mathematical review is pending.

Consider a convex solid of uniform density with ten corners, seventeen edges, one hexagonal face, two pentagonal faces and six triangular faces. Suppose it has just one stable resting face and one unstable balancing corner, with nondegenerate equilibria. **Its face layout must have trivial symmetry.** Here a symmetry of the layout is a permutation of its corners preserving every face and edge incidence. The theorem therefore excludes a symmetric layout even when unequal lengths and angles break all symmetries of its actual shape.

Exactly fourteen of the 633 ten-corner layouts have these face sizes. Five of the fourteen admit a nonidentity incidence symmetry. The proof excludes all five and two further layouts. The two additional layouts have a four-corner group of triangular faces on one side of their three large faces and a six-corner group on the other.

| Layout | Incidence symmetry | Spanning trees | Rooted corner assignments | Choices including stable face | Integer matrix checks |
|---:|:---:|---:|---:|---:|---:|
| 42 | Yes | 4,635 | 1,460 | 4,064 | 38,996 |
| 75 | Yes | 4,560 | 1,380 | 3,608 | 36,442 |
| 101 | Yes | 4,720 | 1,382 | 3,820 | 31,170 |
| 102 | No | 4,669 | 1,286 | 3,593 | 61,606 |
| 155 | No | 4,501 | 1,217 | 3,509 | 62,974 |
| 225 | Yes | 4,557 | 1,402 | 3,840 | 35,523 |
| 485 | Yes | 4,810 | 1,646 | 4,254 | 43,212 |

The checker regenerates the atlas, recovers the fourteen face layouts, and computes their incidence symmetry groups. It then enumerates the complementary vertex and face trees in each of the seven layouts above. Earlier exact checks leave six possible rooted face-tree shapes and forty-six rooted vertex-tree shapes. After the earlier screens, 9,773 rooted corner assignments and 26,688 choices including the stable face remain across these layouts. The exact replay checks all of them with 4,558 distinct local proof files and 309,923 integer positive-definiteness checks, in addition to the shared prerequisites. Layouts 101, 225 and 485 also have earlier standalone exclusions.

Download and extract the archive, then run `python -B -S e17dual_bound_shape_check.py` with assertions enabled. [Complete proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-seven-belt-layouts.zip)

The archive contains 143,487,005 bytes and has SHA-256 `19fbc97c0f49f438c2f43e5d318acf7a5f8f727f6a5d1819ba730fcba8a6fd5e`.
