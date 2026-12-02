# A hexagonal symmetry obstruction and tetrahedral supporting planes

Research directed by Taylor Bereiter. Proof development, computation and exact verification by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**A ten-corner, seventeen-edge prize solid cannot have a face layout with a combinatorial involution whose only invariant face is a hexagon.** An involution here exchanges corners in pairs or fixes them, preserves which corners and edges bound each face, and returns each label to its starting position when applied twice. The hexagonal face is fixed as a set. This condition on the face layout covers even geometrically asymmetric realizations.

Enumerating the graph symmetries of all 633 original layouts gives exactly 11 with this involution: 42, 101, 225, 304, 326, 394, 443, 553, 554, 555, 607. Seven had already been excluded at the previous cutoff. The four remaining were layouts 326, 394, 443 and 607. Among all layouts still open in this census, 43 have a nonidentity combinatorial symmetry and 483 have only the identity.

This batch rules out every realization of layouts 326, 394, 443, 486, 489, 506, 607, 632. The starting ledger contained 99,501 assignments on 534 layouts. The new certificates exclude 923 and leave 98,578 on 526 layouts. An assignment specifies an uphill spanning tree of the physical edges, the unstable corner, and the resting face associated with the complementary tree. [Gömböcedron project](README.md)

| Layout | Starting assignments | Excluded by shared proofs | Further excluded by local proofs | Remaining |
|---:|---:|---:|---:|---:|
| 326 | 108 | 0 | 108 | 0 |
| 394 | 60 | 1 | 59 | 0 |
| 443 | 70 | 5 | 65 | 0 |
| 486 | 66 | 2 | 64 | 0 |
| 489 | 52 | 0 | 52 | 0 |
| 506 | 54 | 2 | 52 | 0 |
| 607 | 71 | 0 | 71 | 0 |
| 632 | 59 | 0 | 59 | 0 |

## Supporting planes on a tetrahedral partition

Divide the body into tetrahedra using its own corners. Different tetrahedra may have different supporting planes, and the cells can have different apexes. Whenever three corners of a cell lie in a true facet, take the perpendicular foot $z$ from the volume centroid to that facet's plane. With the centroid at zero, the plane has equation $x\cdot z=|z|^2$. All the vertices satisfy $-3|z|^2\le x\cdot z\le |z|^2$, using the reflected one-third copy inside a three-dimensional convex body about its centroid. Normalize the greatest corner radius to one. The seventeen-edge radius-ratio bound gives $4/1681\le |z|^2\le1$. Each foot may lie anywhere on its plane. [Radius bound](seventeen-edge-radius-20-5.md)

For each cell form the Gram matrix of the ten corner vectors and up to three of its supporting-plane feet. Multiply this positive semidefinite matrix by the cell's true fraction of total volume. The ten-corner portions add to the physical corner Gram matrix. The weighted sums of the four corners of each tetrahedron add to zero by the volume centroid equation. The squared norm of each physical or auxiliary vector is at most one. The total scale of the global matrix and the cell matrices is exactly two. These facts justify the integer verifier's rounding allowance.

A source can allow several candidate cells. To transport it, label the actual uphill tree in the source order and find a valid subdivision using allowed cells. Verify that every supporting triple required for a selected cell belongs to a physical facet. Assign zero weight to unused cells. The same exact contradiction then applies. The 9 shared proofs rule out 393 marked assignments on 141 layouts. After accounting for overlap, 497 local certificates exclude another 530 assignments.

Some shared certificates also use the corner-average offset and a second apex subdivision. For each of the nine other corners, let $w_i$ be its incidence weight in that subdivision. The weighted matrices $w_iG$ and $(1-w_i)G$ sum to $G$. The nine weights sum to three, and the volume centroid equation gives the weighted sum of the nine vectors as the negative of the apex vector. Each such subdivision adds nine units to the rounding budget. [Ten-percent corner-average bound](ten-percent-centroid.md)

The local connected-core certificates also apply lower bounds for the volume omitted by seven- and eight-corner connected subtrees. These are used only on verified physical partitions for the indicated tree. [Connected-core volume theorem](connected-core-volume.md)

## Reproduction

A clean extraction reproduced the 99,501-assignment baseline and checked all 506 certificates in 23.7 seconds. It verified 14,394 positive-definite integer matrices. The proof archive contains 53,962,950 bytes and has SHA-256 `7fddb613497de3c9461cb427fe81b8c44304b9e9a8c89dee8ab9cd571efcf399`.

Extract the proof archive and run `python -B -S replay.py PATH_TO_ARCHIVES --workers 4` with the two prerequisite ZIPs in the specified directory. Add `--prior` to rebuild the starting ledger from its own release dependencies. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-hexagon-involutions-and-tetrahedron-supports.zip) · [534-layout census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-534-layout-joint-census.zip) · [Geometry and exact arithmetic library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)
