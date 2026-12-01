# Seventy marked exclusions across eight 17-edge layouts

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

A possible homogeneous convex Gömböc with seventeen edges, two triangular faces and seven quadrilateral faces must avoid **70 further marked placements across eight layouts**. A placement specifies the corner proposed as the unique unstable equilibrium and the tree of actual edges along which the distance from the center of mass increases toward it, as selected by the complementary-tree theorem. For these placements the proof exhausts every possible choice of the unique stable face. Each of the eight layouts still has other placements. [Earlier results for this face list](prism-cube-seventeen.md)

Nineteen new certificates each work on two different layouts. To see why that is possible, draw diagonals on the quadrilateral faces of two layouts until both give the same subdivided surface. The two configurations may disagree about which diagonals are actual edges. They can still agree that a fourth corner must lie on a particular side of a plane through three labeled corners. This restricts the sign of a tetrahedron's oriented volume. We retain precisely the inequalities used by the proof that hold on both layouts, allowing a zero volume when corners become coplanar. Their common volume signs, uphill directions and uniform-centroid equations suffice to rule out 38 placements.

A second calculation tested other ways to fit 22 earlier certificates to the original faces. This proved 32 additional placements. Seven of these use two tetrahedral subdivisions of the same solid, taken from different corners. The two groups are disjoint. The saved ledger contained 1,036 open placements when it was recorded, and the 70 placements accounted for 176 of its open stable-face choices.

| Layout | Open placements in saved ledger | Earlier certificates on additional placements | New paired certificates | Stable-face choices covered |
|---:|---:|---:|---:|---:|
| 406 | 236 | 0 | 3 | 8 |
| 557 | 74 | 1 | 7 | 13 |
| 558 | 134 | 0 | 16 | 31 |
| 565 | 109 | 3 | 2 | 5 |
| 592 | 232 | 14 | 10 | 66 |
| 622 | 110 | 10 | 0 | 41 |
| 623 | 82 | 1 | 0 | 6 |
| 626 | 59 | 3 | 0 | 6 |
| **Total** | **1,036** | **32** | **38** | **176** |

The archive contains the individual marks, both original face lists for each new certificate, their vertex relabelings, the earlier source certificates, and the two absolute tree classifications used as prerequisites. After extracting it, run `python -B -S check_shared_volume_signs.py` with assertions enabled. The checker regenerates the 633-item atlas and checks 933 positive definite matrix blocks for the earlier sources and 2,800 for the new ones, in addition to replaying the prerequisites. The SHA-256 digest of the ZIP is `711786e7670626f35e3918fb32f6bcde0a71e560518ecaff2af87070c3ad1a9b`. [Download the certificates and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-shared-volume-signs.zip)
