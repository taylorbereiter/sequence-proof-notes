# Transferring exact volume proofs across seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development, computation and exact arithmetic checks by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**The face layouts 173, 213, 215, 398, 545, 585 cannot realize a homogeneous convex solid with exactly one stable face, one unstable corner and no saddles in the nondegenerate prize class.** Each layout records which faces, edges and corners meet. The theorem covers every convex realization with those incidences. In the ten-corner, seventeen-edge branch, 534 of the original 633 layouts remain in this census. [Prize problem](README.md)

The starting census contained 168,825 assignments on 540 layouts. Each assignment specifies a physical spanning tree, its unstable corner, and a stable face on the complementary tree. This round excludes 13,711 distinct assignments, leaving 155,114. [Previous census](physical-and-polar-joint-census.md)

| Target layout | Starting assignments | Excluded by transferred proofs | Further excluded by local proofs | Still open |
|---:|---:|---:|---:|---:|
| 173 | 105 | 10 | 95 | 0 |
| 213 | 3 | 0 | 3 | 0 |
| 215 | 79 | 6 | 73 | 0 |
| 398 | 96 | 15 | 81 | 0 |
| 545 | 106 | 9 | 97 | 0 |
| 585 | 2 | 0 | 2 | 0 |

We reused 1,627 earlier multiple-fan proofs on 9,625 rooted physical trees. They rule out 13,360 assignments across 535 layouts. The 279 local proofs exclude a further 351 assignments after accounting for overlap.

A volume fan divides the solid into tetrahedra that meet at a chosen vertex. For a homogeneous solid, any such subdivision gives the same volume and center of mass. To reuse a certificate on a different layout we match its rooted tree, verify that the transported triangles really triangulate each boundary face away from the apex, and check the orientation or coplanarity needed by each identity involving five corners. Tetrahedra that flatten on a new face then have zero weight. The signed identities and scalar comparisons used in the original contradiction therefore hold on the target realization. A local proof that also uses the resting face is attached only to its specified physical placement. [Previous examples of transfer](six-layout-equilibrium-batch.md)

## Reproduction

A fresh extraction reproduced the starting ledger and all 1,906 certificates in 74.2 seconds. It verified 71,859 positive-definite integer matrices. The archive contains 58,583,882 bytes and has SHA-256 `08429d0c783da0535571e4241da9b98102b4a83c145d8eb7b3935182a353918e`.

Download the proof, the 540-layout census and the layout-519 proof library from the project release. Extract the new proof, place the two prerequisite ZIPs in a directory, and run `python -B -S replay.py PATH_TO_ARCHIVES --workers 4`. The checker authenticates the prerequisites, replays the integer equations, verifies each geometric binding, and rebuilds the detailed exclusion list. Add `--prior` to reproduce the 540-layout starting ledger from its five published prerequisites. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-transferred-volume-fans-and-layouts.zip) · [540-layout census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-540-layout-joint-census.zip) · [Exact geometry library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)
