# Equilibrium exclusions across six seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development, computation and exact certificate replay by OpenAI Codex. December 3, 2026. Computational preprint. External mathematical review is pending.

**A homogeneous convex polyhedron with layout 214 or 231 cannot have exactly one stable face, one unstable corner and no other equilibria, all nondegenerate.** Each layout specifies which faces and edges meet. The exclusion covers every choice of dimensions and angles realizing that arrangement. A second exact theorem closes layouts 235 and 468 when combined with this batch. All four belong to the ten-corner, seventeen-edge branch. [Project and prize question](https://github.com/taylorbereiter/sequence-proof-notes/blob/b5e5437/geometry/gomboc/README.md)

The starting inventory contained 266,837 possible assignments of a physical spanning tree, its unstable corner and the proposed stable face at the root of the complementary tree. The six selected layouts had the smallest remaining case counts. The batch alone eliminates 754 distinct assignments and leaves 266,083 across 542 layouts. [Exact starting census](https://github.com/taylorbereiter/sequence-proof-notes/blob/b5e5437/geometry/gomboc/shared-tetrahedra-atlas.md)

| Layout | Starting tree-and-corner choices | Starting assignments | Removed by shared proofs | Further removed by direct proofs | Remaining assignments |
|---:|---:|---:|---:|---:|---:|
| 214 | 63 | 94 | 2 | 92 | 0 |
| 585 | 65 | 116 | 2 | 112 | 2 |
| 231 | 72 | 122 | 0 | 122 | 0 |
| 235 | 80 | 137 | 4 | 132 | 1 |
| 213 | 82 | 142 | 0 | 134 | 8 |
| 468 | 110 | 146 | 0 | 145 | 1 |

Five certificates apply to more than one layout. They remove 17 distinct assignments, including nine on layouts 203, 215 and 337, outside the selected six. The 514 direct certificates exclude a further 737 assignments. A fresh extraction and replay reconstructed all 519 certificates and proved positive definiteness of 15,592 integer matrices. An independent implementation checked the symmetries and reproduced all 754 exclusions. It also replayed the 1,136 matrices in all seven signed-corner certificates using reverse-order integer elimination. The largest arithmetic error allowance was 9,186,586,603 against a strict limit of 10,000,000,000.

Each direct proof applies to a specified rooted corner tree. Some give a contradiction before a resting face needs to be specified. Other proofs simultaneously constrain the stable and unstable contacts. Every tetrahedral subdivision of the solid computes its same volume and first moment. The exact contradictions combine these identities with necessary scalar products for the physical corner tree. To transfer a proof between face arrangements, its corner labeling, its subdivision, its coplanarities and any marked scalar products used must remain valid on the new layout. The verification uses the true center of mass throughout. [Earlier whole-layout method](https://github.com/taylorbereiter/sequence-proof-notes/blob/b5e5437/geometry/gomboc/layout-615-complete.md) · [Shared subdivision geometry](https://github.com/taylorbereiter/sequence-proof-notes/blob/b5e5437/geometry/gomboc/shared-tetrahedra-atlas.md)

## Reproduction

The ZIP is 62,672,404 bytes. Its SHA-256 is `588950f2a20a4420373d21df282288d8eac7e80300092a5aed40b32c26fd5c17`.

Extract the batch proof and place the three prerequisite ZIPs together in one directory. Run `python -B -S replay.py PATH_TO_ARCHIVES --workers 3`. This rebuilds the 266,837-assignment ledger from the two authenticated prior publications, verifies every new integer certificate, and matches the resulting masks to `excluded.json.gz`. The `--replay-prior` option reruns the two published prerequisite theorems using their own additional dependencies. The batch proof only needs Python 3 with its standard library. The optional upstream checks also use Node.js. [Batch proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-six-layout-equilibrium-batch.zip) · [Shared-tetrahedra prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shared-tetrahedra-atlas.zip) · [Polar-face prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nearest-polar-face.zip) · [Layout-519 verification library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)

## Two more complete exclusions

The single assignment left on layout 235 has edge mask 76691, unstable corner 8 and stable face 1. The single assignment left on layout 468 has edge mask 117131, unstable corner 1 and stable face 4. The separate physical resting-face atlas excludes both. Across all 544 starting layouts, 253 assignments occur in both proof sets. Their union removes 69,811, leaving 197,026 across 540 layouts. The two proofs together leave five assignments on layout 213 and two on layout 585. These totals refer to these two proof sets at the specified cutoff. [Physical resting-face atlas](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-physical-resting-face-atlas.zip)

Run `python -B -S check-six-layout-intersection.py PATH_TO_ARCHIVES` with both proof archives and the shared-tetrahedra and polar-face prerequisites. The checker authenticates each archive and recomputes the intersection and union from its individual physical assignments. [Intersection checker](check-six-layout-intersection.py)
