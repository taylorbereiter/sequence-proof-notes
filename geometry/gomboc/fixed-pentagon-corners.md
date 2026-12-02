# A symmetry-fixed peak on a preserved pentagonal resting face has degree three or five

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Suppose the unique resting face of a 17-edge Gömböcedron is a pentagon preserved by a nonidentity symmetry of its layout. If the unique unstable corner is the corner fixed on this pentagon, exactly three or five physical edges meet there. Exactly one edge from that corner is preserved, and it leaves the resting face.**

A Gömböcedron has uniform density and exactly one stable resting face, one unstable corner, and no saddle. A layout symmetry is a relabeling that preserves incidences of its corners, edges and faces. It applies to a whole collection of three-dimensional shapes even when their edge lengths differ. At seventeen edges, previous results force ten corners and nine faces. [Problem statement and bounds](README.md) · [Nine-corner exclusion](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-complete.zip)

## What the symmetry fixes

Any symmetry of a convex polyhedral layout is determined by its action on one incident corner, edge and face. From this choice one can trace the boundary cycle of the face, cross its edges and continue on the other faces. The action on these triples is free, so the symmetry group order divides four times the number of edges. For seventeen edges the divisor is 68. An automorphism of order 17 would act trivially on the corners since every corner has degree at least three and there are at most eleven of them. It would then be the identity. Cauchy's theorem shows that the group order divides four.

Across all 633 ten-corner layouts, 533 have the trivial symmetry group, 93 have group order two and seven have group order four. The seven are 188, 553, 554, 555, 593, 620, 630. All seven were eliminated before this round. Thus any 17-edge candidate can have at most one nonidentity layout symmetry. This observation uses the earlier verified exclusions. [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-522-contact-census.zip)

A nonidentity symmetry preserving a pentagon has to act as a reflection there. Fixing the boundary pointwise would fix an incident corner-edge-face triple, and no rotation of order five divides the group order. Its reflection fixes one corner and the opposite edge as a set. Now circle the fixed corner: its incident edges occur in a cycle, with each intervening face represented by a side of that cycle. The pentagon corresponds to a preserved side whose endpoints exchange. If the corner degree is odd, the reflection also fixes exactly one vertex of the cycle and no second side. This is the unique preserved physical edge pointing away from the pentagon.

Two independent enumerations, by vertex permutations and by continuing a directed boundary edge across faces, found the same symmetry groups for all 633 layouts. There are thirteen layouts with an invariant pentagon whose unique fixed corner has degree outside three and five. They are 306, 429, 486, 489, 495, 506, 514, 570, 575, 587, 589, 630, 632. Ten were previously excluded. This round excludes individual assignments across the three target layouts. The fixed-corner bound for valence six or higher still has layout 570 to test.

| Layout | Starting assignments | Newly excluded | Remaining |
|---:|---:|---:|---:|
| 570 | 95 | 65 | 30 |
| 575 | 87 | 70 | 17 |
| 587 | 58 | 48 | 10 |

Six joint assignments from three layouts remained under both contact conditions in the starting ledger. Each had four edges at the fixed corner. The exact tests exclude all six. With the resting face and the unstable corner allowed elsewhere, the layouts still requiring checks in this thirteen-layout family are 570, 575, 587.

An independent graph-isomorphism checker reproduced the original thirteen layouts and all six assignments. A second arithmetic audit checked the last assignment on layout 570, tree 85420, corner 8, face 4. Both elimination orders verified all 182 integer matrices, with a rounding charge of 30,802,022 against an allowance of 10,000,000,000.

The complete starting ledger had 81,508 joint assignments and 522 layouts. This round eliminates 183 assignments, leaving 81,325 across 522 layouts when applied alone. Each assignment specifies a true tree of uphill edges, its unstable corner and the stable face on the complementary tree. The edge bounds remain 17 and 278.

## Deleting two corners in opposite orders

Take two nonadjacent simple corners $A,B$ of a uniform convex polyhedron. A simple corner and its three neighbors bound a tetrahedron which is cut off when the corner is removed. The two corner tetrahedra have disjoint interiors, and deleting one preserves the three neighbors of the other. Write $a,b$ for the two volume fractions and $t_A,t_B$ for the sums of the four corner vectors in the respective tetrahedra. Take the original volume centroid as the origin. With at least four remaining corners and positive remaining volume, the centroids $g_A$ after deleting $A$ and $g_{AB}$ after deleting both satisfy

$$4g_A=-a t_A/(1-a),\qquad 4g_{AB}=-(a t_A+b t_B)/(1-a-b).$$

The simple-corner displacement theorem applied to $B$ in the reduced body puts $4(g_{AB}-g_A)$ in the tetrahedron of $B$ translated by $-B$. Multiplying by $(1-a)(1-a-b)$ yields nonnegative weights $e_i$ on the four corners $x_i$ of that tetrahedron, with

$$b t_B + ab(t_A-t_B)+\sum_i e_i(x_i-B)=0,\qquad \sum_i e_i=(1-a)(1-a-b).$$

Reversing the deletion order exchanges $A,B$ and uses the same product $ab$. This holds without any assumption of equal cap volumes. In the matrix test, $ab$, $a^2$, and $b^2$ each multiplies the physical Gram matrix once and the two sets of centroid equations share these blocks. The inequalities $0\le ab\le a,b$, $(a+b)^2\le a+b$ and $(a-t)^2\ge0$ for fixed rational $t$ hold for the actual cap fractions. An involution can identify a useful pair of nonadjacent corners to test without imposing equalities on their coordinates. The final cover was obtained using the other signed-volume and centroid conditions. [Single-corner theorem](simple-corner-centroid.md) · [Earlier signed-volume and support-plane tests](five-fixed-faces.md)

## Reproduction

Extract the archive and run `python -B -S replay.py PATH_TO_ARCHIVES --workers 4`. Place the 522-layout starting census and the layout-519 geometry library at that archive path. Adding `--prior` rederives the starting census. [Exact certificates and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-fixed-pentagon-corners.zip) · [Geometry library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)

A fresh extraction replayed all 169 source certificates and 11,191 positive-definite matrices. The archive contains 30,398,029 bytes and has SHA-256 9244067a1c32e6f438d75221f369294c08648d661af160d9eca8e90071459239.
