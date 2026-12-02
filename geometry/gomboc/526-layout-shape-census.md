# Eight further layouts excluded, with 126 surviving pairs of tree shapes

Research directed by Taylor Bereiter with proof development and exact computation by OpenAI Codex. December 3, 2026. External mathematical review is pending.

**A seventeen-edge Gömböcedron can no longer have any of layouts 326, 394, 443, 486, 489, 506, 607 or 632.** This covers every realization of their face graphs. In particular, all eleven original layouts admitting a graph involution whose only setwise fixed face is a hexagon have now been excluded. The graph can have that symmetry even when the actual solid has no geometric symmetry. The bounds for the minimum remain **17 through 278 edges**. [Whole-layout proofs and symmetry classification](hexagon-involutions-and-tetrahedron-supports.md) · [Previous census](534-layout-census.md)

Of the original 633 face layouts, **526 retain at least one assignment**. Each assignment specifies a physical spanning tree, its unstable corner and the resting face of the complementary face tree. Only **34 corner-tree shapes and five face-tree shapes** occur in the remaining census. Of the 170 pairs their separate counts would allow, **126 actually occur**. None of these counts proves that a surviving pair has a geometric realization. [Corner-tree theorem](rare-corner-trees-at-seventeen-edges.md) · [Face-tree theorem](five-polar-trees-at-seventeen-edges.md)

| Proof group | Assignments excluded on the starting census | Additional assignments after earlier rows |
|---|---:|---:|
| Long-fork face tree and associated exclusions | 26 | 26 |
| Nine rare corner trees and joint conditions at the resting face | 185 | 185 |
| Three-edge corner geometry | 4,324 | 4,320 |
| Whole layouts and transferred supporting-plane proofs | 923 | 886 |
| **Combined** | | **5,417** |

**94,084 of the previous 99,501 assignments remain.** The joint replay verifies five archive digests, checks the union twice, and reconstructs the corner and face trees of every surviving assignment from the original edges. The supplement includes the remaining assignments, per-layout counts and the full 126-entry table of shape pairs. [Combined census and exact recount](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shape-orders-joint-census.zip)

One new condition links the two equilibrium contacts. If two leaves of the canonical corner tree are seven steps from the unstable corner, they must have the same parent. There is a third leaf, either one or seven steps from that corner. The resting face has exactly two children in the matching face tree. A separate projection test determines which corners can lie on the opposite supporting plane when the corner tree is a path with six- and three-step arms. [Joint seven-step theorem](rare-corner-trees-at-seventeen-edges.md) · [Opposite supporting plane](opposite-corner-orders.md) · [Corner volume and matched slacks](centroid-corner-slacks.md)

On the construction side, two coordinated cuts and an affine change give a checked 277-edge solid with one stable face, one saddle and two unstable corners. The radius over which the trapping-group test guarantees a second unstable balance fell from 4.624% to 2.261% of the outer radius. Crossing that threshold gives no guarantee that a balance point disappears. The verified qualifying solid still has 278 edges. [Coupled cuts, coordinates and checks](272-edge-coupled-cuts.md)

The joint census archive has SHA-256 `ec6efaf551c8f42244a23174b935f2147d6acb2d23f56cfac4c73f8a72254a1a`.
