# Seventeen-edge layout 339 is excluded, with transferable proofs on other layouts

Research directed by Taylor Bereiter, with proof development, computation and exact certificate replay by OpenAI Codex. December 3, 2026. Computational preprint. External mathematical review is pending.

**Every convex, uniform-density realization of layout 339 fails to exhibit precisely one stable face, one unstable vertex and no other equilibria, all nondegenerate.** The same proofs also constrain other face layouts. Across the frozen 546-layout census, the 159 transferable certificates alone eliminate **18,922 previously surviving assignments on 277 layouts**, counting each assignment once. This figure includes layout 339, and uses the 709,588-assignment baseline after the peak, resting-face and tree-depth rules. Every layout still has assignments after the transferable certificates alone. [Earlier atlas census](peak-return-atlas.md) · [Research problem](README.md)

Here an assignment specifies a tree of physical edges, the proposed unstable corner, and the proposed stable face. One certificate giving a contradiction for the corner tree rules out every choice of stable face for that tree. Each claim is independent of edge lengths, angles and coordinates within the stated face layout.

## A median layout chosen in advance

The original workload study left 1,619 assignments on the median layout. Two layouts reached that count, and this test used the lower atlas ID, 339. It has 10 corners, 17 edges and nine faces. Its face boundaries in cyclic order are (0,1,6), (0,3,2,1), (0,6,4,7,3), (1,2,9,8,6), (2,3,7,9), (4,8,5,7), (4,6,8), (5,8,9) and (5,9,7). Its only combinatorial relabeling is the identity. [Workload comparison and baseline](seventeen-edge-workload.md)

| Exhaustive step on layout 339 | Assignments remaining |
|---|---:|
| 5,466 spanning trees, with possible roots after the earlier shape, angular and fan tests | 3,749 |
| Incoming-edge rules for triangular rests and trivalent peaks | 1,619 |
| Additional rule for a quadrilateral resting face | 1,410 |
| Additional depth, pentagon and four-valent peak rules | 1,190 |
| Local and transferable certificates in this archive | 0 |

On the 1,410-assignment baseline the 1,002 native certificates cover 1,262 marks, and the 159 transferable certificates cover 335. These sets overlap in 248, so their union contains 1,349. The separate peak and resting-face rules cover 220 marks, including 159 also in that union. This gives 1,190 additional covered assignments on the later 1,190-assignment baseline. The archive lists every remaining triple in native atlas labels. [Joint-contact certificate method](layout-201-complete.md)

## Why a certificate applies to different solids

A common subdivision divides a solid into seven tetrahedra. The face between two groups of tetrahedra can separate the groups throughout every convex realization of the layout. The checker uses such separating faces to identify convex unions. Coning a union from one of its corners gives another subdivision of exactly the same region. Each resulting partition gives the same total volume and the same first moment of the solid. The volume of every cell is nonnegative, and the centroid of a tetrahedron is the mean of its four corners.

The certificate combines these identities with the scalar-product comparisons of the chosen uphill tree. It writes the contradiction in terms of Gram matrices multiplied by nonnegative volume fractions. The checker rebuilds the signed integer matrices, including the effects of rounding, and verifies positivity by exact arithmetic. To transfer a certificate, an explicit vertex bijection must send its marked tree to true edges, preserve the marked corner, and carry its subdivision and any flat cells to valid ones on the new layout. No symmetry of the physical solid is required. [Geometry of the common tetrahedral subdivisions](axial-fan-exceptions.md)

Before cross-checking earlier exclusions, the archive verifies 17,029 distinct tree-and-corner bindings on 277 layouts. Against the frozen post-quadrilateral census, these exclude 20,818 additional joint assignments on 277 layouts. The later peak, pentagon and depth rules already cover 1,896 of those assignments. This is the overlap removed from the headline count.

The three other layouts with the most additional exclusions appear below. `coverage-by-layout.json` records the same comparison for all 546 layouts.

| Layout | Before transfers | Removed by transfers | Remaining after transfers |
|---:|---:|---:|---:|
| 218 | 1,273 | 212 | 1,061 |
| 94 | 1,468 | 210 | 1,258 |
| 464 | 1,206 | 207 | 999 |

Of the 18,922 transferred exclusions, 280 apply to layout 339 and 18,642 apply to 276 other layouts. The layout-specific certificates remove the other 910 assignments on 339. Relative to the published 709,588-assignment census, the combined result leaves 689,756 assignments spread over 545 layouts. Later geometric restrictions can overlap with the assignments counted here.

## Reproduction

Extract the layout-339 archive and put the two prerequisite archives in the same directory as each other. Run `python -B -S replay.py PATH_TO_519_ZIP --workers 3` from the extracted layout-339 directory. The checker authenticates the two prerequisite ZIPs. It replays the earlier geometric results, rebuilds the 339 baseline, verifies all integer certificates and vertex bijections, recomputes the cross-layout overlap, and compares every unexcluded triple with `remaining.json`. Python 3 and Node.js are needed. The search used numerical software to discover the integer proofs. Verification uses the Python and Node.js standard libraries. [Layout-339 archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-layout-339-transfer-round.zip) · [Layout-519 prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip) · [Peak and resting-face prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-return-atlas.zip)

The layout-339 archive contains 100,927,216 bytes. Its SHA-256 digest is `d161b87928f61d202e051e3bbf5a375fd6eb881ab35fb9c139d5f7906e84fe62`.

A clean extraction verified all 1,161 geometry certificates and 33,197 positive definite integer matrices. Of these matrices, 17,396 belong to the transferable proofs. The largest roundoff allowance was 7,045,154,126 against a strict budget of 10,000,000,000. The replay rebuilt 5,466 physical spanning trees and found zero surviving assignments on layout 339.
