# Six further face layouts ruled out at seventeen edges

Research directed by Taylor Bereiter, with proof development, computation and replay by OpenAI Codex. December 3, 2026. External mathematical review is pending.

**Layouts 173, 213, 215, 398, 545 and 585 cannot realize a Gömböcedron in the nondegenerate prize class.** The result covers every convex realization of these face arrangements. **534 of the original 633 layouts** retain at least one marked case. The minimum edge count is still between **17 and 278**. [Previous census](physical-and-polar-joint-census.md) · [Certified 278-edge construction](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

At the previous cutoff, 168,825 assignments on 540 layouts survived. An assignment consists of a tree on the corner graph, a designated unstable corner, and a designated stable face. Different proof methods can eliminate the same assignment. The last column gives the number first excluded on each row.

| Proof method | Assignments excluded by the method | Additional assignments excluded |
|---|---:|---:|
| Transferred volume proofs and targeted layouts | 13,711 | 13,711 |
| Tetrahedral moments and supporting planes | 19,547 | 19,059 |
| Triangular walls in the polar polyhedron | 44,736 | 36,554 |
| **Combined** | | **69,324** |

**99,501 assignments remain.** Two independent counting procedures give the same surviving bits for every tree and layout. The combined archive includes the per-layout counts, the full surviving assignments, and the program that checks the union. The four inputs are named by digest and are available separately in the same release. [Combined census and recount](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-534-layout-joint-census.zip)

For example, layout 215 had 79 possible assignments. Six fell to proofs first found on other layouts. Direct contradictions eliminate the other 73. In another family, two uphill arms of five and four edges at the unstable corner force three particular corners to form a real triangular face. The tetrahedron joining it to the unstable corner holds more than 1/64 of the total volume. On the face side, a triangle five steps from the resting wall in a polar uphill tree can touch at most one of its four ancestors before its parent. Each rule applies for all coordinates satisfying its hypotheses. [Six complete layouts](transferred-volume-fans-and-layouts.md) · [Physical tetrahedral proof](physical-tetrahedron-cuts.md) · [Triangular-wall theorem](triangular-wall-shortcuts.md)

On the construction side, every plane cut that removes only the surplus corner of one particular 272-edge near miss leaves at least two unstable corners after the center of mass is recomputed. The certificate covers 5,885 parameter regions including the boundary cases. It explains why sharpening that single cut could never yield a qualifying solid from that starting point. [Single-corner cut obstruction](272-edge-single-corner-cuts.md)

The combined census archive has SHA-256 `277583b5d9de8af7c0da28280058cc95f2b44a1653c3af46708f2a6c10022215`. The physical tetrahedral archive has SHA-256 `f4b586b4e6c3882aa2e9de95e32e36c9f1e6178ea4bf51b41d55a8aedb41e009`.
