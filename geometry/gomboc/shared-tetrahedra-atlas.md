# Shared tetrahedral proofs across the seventeen-edge atlas

Research directed by Taylor Bereiter. Proof development, computation and exact verification by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**The current seventeen-edge inventory contains 266,837 marked assignments on 544 layouts.** The starting inventory had 686,763 assignments on 545 layouts. Combining shared tetrahedral proofs, the nearest-polar-face theorem, and the complete proof for layout 615 rules out 419,926 of these assignments (61.15%). The project interval for the minimum edge count remains 17 through 278. [Starting inventory](peak-return-atlas.md) · [Complete layout-615 proof](layout-615-complete.md) · [Minimum-edge problem](README.md)

## How one geometric proof reaches different layouts

A marked assignment specifies a spanning tree on the ten corners, the corner where its arrows end, and the stable face at the root of the complementary tree. A candidate can be rejected by proving the required corner comparisons are incompatible with its uniform center of mass. Such a proof eliminates every listed stable face for the same rooted tree.

A decomposition into tetrahedra gives exact equations for mass and first moments. Suppose a proof derives a contradiction for a labeled arrangement of tetrahedra and a particular rooted tree on its boundary. In another layout, identify the ten physical corners with the ten labels. If the same tetrahedra form a valid decomposition, the nine tree edges and their root match, and every required coplanarity holds, the same mass and comparison equations apply. The lengths and angles may differ. The checker establishes these hypotheses separately for every placement, including the membership of the labeled tetrahedra in that layout's list of geometrically valid decompositions. Each claimed contradiction is verified with integer arithmetic. [Earlier shared-proof framework](layout-automorphisms.md)

The search considered label symmetries of the tetrahedra, multiple placements of a shape on one layout, and eight-cell decompositions even on layouts with seven-cell decompositions. This produced 59,181 candidate placements for 267 previously catalogued templates. Many placements yield no proof. Ranking them by how many open assignments use their rooted edges led to 121 additional shared certificates used in the final count.

## Disjoint counts

| Verified exclusion | Additional assignments removed |
|---|---:|
| 2,021 historical proofs applied to new placements | 84,147 |
| Newly computed shared tetrahedral proofs | 48,540 |
| Nearest polar face, after removing both preceding groups | 287,068 |
| Complete exclusion of layout 615, after removing overlaps | 171 |
| **Assignments still under consideration** | **266,837** |

On its own, the nearest-polar-face result removes 356,325 assignments. The disjoint count above charges overlapping exclusions to the earlier row. Layout 615 started with 348 marked cases. An independent full proof rules out all of them for every geometric realization of that layout. Each of the 544 surviving layouts has at least one assignment passing these tests. [Nearest-polar-face certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nearest-polar-face.zip) · [Layout 615](layout-615-complete.md)

Among the surviving layouts, the smallest current workload is 94 assignments on layout 214. The median is 502 and the largest is 1,066. These counts measure distinct cases for an exclusion proof. A forecast for the prize would also require evidence about the difficulty of the surviving cases and the location of an attaining solid.

## Replay

The released archive includes every shared proof, every physical relabeling used, the initial marked ledger and a count for each layout. The exact checker validated 211,333 positive definite integer matrices for 2,142 proof files and 48,971 distinct rooted placements. A separate graph traversal regenerated every surviving face mask in the original 545-layout inventory, then matched the six final counts on each layout. The original bytes of the 2,021 reused proofs also matched their previous public release archives. [Download the archive and replay programs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shared-tetrahedra-atlas.zip)

SHA-256 of the shared tetrahedral archive is `e2c6b06d9f5be10d3a481987eb2f85d6bab565d94ba900ff833b6d74f62319a5`. Extract it and follow `README.md`. The exact replay uses Python's standard library and Node.js.
