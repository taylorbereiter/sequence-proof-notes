# Volume identities for tetrahedral subdivisions and a test on four symmetric layouts

Research directed by Taylor Bereiter. Proof development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**A tetrahedron in a convex solid and the pyramid from its boundary triangle to the center of mass determine each other’s volumes once their heights are known. Applying this to every boundary triangle gives exact equations linking a subdivision to the center of mass.** We tested these equations alongside existing geometric methods on four seventeen-edge layouts. The layouts still open in this family are 131, 316, 495, 505.

Two enumerations of the original 633 layouts found the same twelve with an involution fixing at least five faces. They are 131, 316, 495, 505, 506, 519, 553, 562, 589, 593, 615, 620. Eight were already excluded in the previous census. One enumeration extends corner relabelings along the graph. The other enumerates permutations of the nine faces that exchange just one or two disjoint pairs and checks that they preserve the sets of faces meeting at every corner. A permutation that fixes every face must also fix every corner, since each corner has a distinct set of incident faces.

This round excludes specific assignments within the listed layouts. There were 94,084 marked assignments on 526 layouts at the preceding cutoff. The present certificates exclude 277, leaving 93,807 assignments on 526 layouts. Each assignment records an uphill physical spanning tree, its unstable corner, and the stable face on the complementary tree. [Previous symmetry result](hexagon-involutions-and-tetrahedron-supports.md)

| Layout | Starting assignments | Excluded by common volume equations | Further excluded by local proofs | Remaining |
|---:|---:|---:|---:|---:|
| 131 | 101 | 0 | 68 | 33 |
| 316 | 85 | 0 | 55 | 30 |
| 495 | 111 | 0 | 80 | 31 |
| 505 | 94 | 0 | 74 | 20 |

## Coupling volumes across a common base

Take the volume centroid as the origin and dissect the solid into tetrahedra with corners at its vertices. Suppose a tetrahedron of volume fraction $m$ meets the boundary in a triangle $F$. Write $v$ for its fourth vertex, $z$ for the perpendicular foot of the facet plane, and $b$ for the volume fraction of the pyramid with apex zero and base $F$. The two tetrahedra have the same base area. Their heights therefore give

$$m|z|^2=b\bigl(|z|^2-v\cdot z\bigr).$$

The selected boundary triangles have disjoint interiors. For their pyramids, $\sum b\le1$ and each $b\le1/4$ by the centroid pyramid bound. For a fixed rooted tree, multiply the Gram matrix of the vertices and the relevant plane foot by each candidate tetrahedral or pyramid volume. Tie the two families together using the displayed equation. A triangle of zero weight, and a tetrahedron unused by a particular physical realization, contribute zero. The remaining centroid pyramids, when included in the strengthened model, use exactly three corners each and obey the same volume centroid equation. [Facet-pyramid volume bound](face-nine.pdf) · [Arbitrary tetrahedral partitions](hexagon-involutions-and-tetrahedron-supports.md)

For a complete boundary triangulation, put $q_F=z_F/|z_F|^2$ and $w_F=m_T/(1-q_F\cdot v_F)$. The opposite corner of a positive-volume cell lies strictly below its boundary plane, so the denominator is positive. The origin pyramids partition the full solid, even when a polygonal facet has several triangles. They give the identities

$$\sum_F w_F=1,\qquad \sum_{F=abc}w_F(x_a+x_b+x_c)=0.$$

The second follows by taking the centroid of each origin pyramid. All triangles contained in any one original facet together carry at most $1/4$ total weight. These conclusions hold for every positive-volume convex polyhedron in three dimensions with uniform density, for every such subdivision. In the numerical model the quarter bound is applied to each selected triangle.

The new common-base model yielded no additional certificate on this census. The local proof methods account for 277 further assignments using 242 exact certificates. Of these, 82 eliminate a rooted tree across every choice of stable face. Four positive controls bind to eight tetrahedral partitions on six previously excluded rooted trees. The checker verifies all 112 positive-definite matrices exactly, with zero rounding loss and 70 nonzero common-base equality multipliers. These examples are excluded from the new tally. The general minimum remains between 17 and 278 edges. [Prize problem](README.md)

## Reproduction

Extract the archive and run `python -B -S replay.py PATH_TO_ARCHIVES --workers 4`. Add `--prior` to rebuild the preceding census from its published dependencies. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-majority-face-involutions.zip) · [526-layout starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shape-orders-joint-census.zip) · [Geometry library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)

The fresh replay rebuilt the preceding census and checked all 4,117 positive-definite matrices in the 242 new certificates, plus 112 matrices in the controls. The proof archive is 21,398,289 bytes. Its SHA-256 digest is `5029879e622d2caf6d2447fc8e0f13616c02a755efa4f854193d7ef550c0c803`.
