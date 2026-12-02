# Four further seventeen-edge layouts excluded

Research directed by Taylor Bereiter, with proof development, computation and exact replay by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Layouts 214, 231, 235 and 468 cannot realize a homogeneous convex solid with one stable face, one unstable corner and no saddles in the nondegenerate prize class.** Every realization of these four face arrangements is covered. Of the original 633 seventeen-edge layouts, 540 still have at least one assignment in the atlas. The verified interval for the minimum remains 17 through 278 edges. [Previous inventory](shared-tetrahedra-atlas.md) · [Prize problem and construction](README.md)

We began with 266,837 assignments on 544 layouts. Each assignment specifies a spanning tree of physical edges, an unstable corner and the stable face of the complementary tree. The final count charges each assignment to the first proof family that excludes it.

| Proof family | Exclusions used on its own | Additional exclusions after preceding rows |
|---|---:|---:|
| Resting face and physical volume centroid | 69,310 | 69,310 |
| True supporting planes in the polar | 42,517 | 28,282 |
| Targeted whole-layout and transferred volume proofs | 754 | 420 |
| **Combined** | | **98,012** |

**168,825 assignments remain.** The proof for the forked physical tree alone forces an edge between its distant leaves and eliminates 8,447 assignments. The polar proofs use the geometry of the walls meeting at the unstable corner. The targeted batch closes layouts 214 and 231 directly. Combining it with the physical resting-face proofs closes 235 and 468 as well. The final census leaves two cases on layout 585 and three on layout 213. These are counts of discrete proof cases. [Physical proof](physical-resting-face-atlas.md) · [Polar proof](polar-supporting-planes.md) · [Targeted batch](six-layout-equilibrium-batch.md)

The accompanying program checks the SHA-256 pins of five public inputs, reconstructs the starting census, and checks each new exclusion against that census. It combines the three lists twice, once using face masks and once using individual triples. Both calculations give the same surviving mask for every rooted tree. The downloadable supplement includes the per-layout totals and exact remaining cases. [Download the combined census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-540-layout-joint-census.zip)

The construction search also identified a four-corner group that traps a second unstable balance on a 277-edge solid. A change of coordinates preserving the face layout reduced its measured escape threshold from 5.4567% to 4.7096% of the outer radius. The final solid still has two unstable corners. [Obstruction proof](277-edge-four-corner-basin.md) · [Verified refit](277-edge-basin-refit.md)

The combined census archive has SHA-256 `1b0cd323e1a19b06df59baa1a0f10dd3814f06f78f7b5dc1d1e6820ad348aea1`.
