# An octagonal face and a three-edge exterior corner force two unstable corners

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Subsequent result.** The remaining three triangulations also have complete certificates. The exterior-degree restriction can be removed. [All ten supporting-face layouts](ten-vertex-octagonal-face-family.md)

**Suppose a homogeneous convex polyhedron has ten corners and an octagonal face. If one of the two remaining corners meets precisely three edges, the solid has at least two strictly unstable corners.** This holds for every realization, regardless of the number of stable resting faces. It covers three of the ten possible layouts with an octagonal face.

| True edges | Edges at the two exterior corners |
|---:|---|
| 17 | 3 and 7 |
| 18 | 3 and 8 |
| 19 | 3 and 9 |

The two exterior corners $A,B$ share an edge. When $A$ has three incident edges, its other neighbors $u,v$ lie on the octagon. One face at $A$ contains $u,v$ and excludes $B$, so it meets the supporting plane of the octagon along a true rim edge $uv$. This face is the triangle $Auv$. The two faces at $AB$ can each be triangulated, when necessary, by drawing a diagonal from $B$ to the neighboring rim corner already joined to $A$. Every other side face belongs to $B$. This produces a single common triangulated cap in which one rim edge supports an $A$-triangle and the seven others support $B$-triangles. The complete classification gives an integer convex realization of each original layout. [All ten layouts and their realizations](ten-vertex-octagonal-layouts.md)

At every corner that is not strictly unstable there is a true incident edge toward which the squared distance from the volume centroid has nonnegative initial slope. Its other endpoint is strictly farther from that centroid. A unique unstable corner would therefore be the root of a directed spanning tree. The verifier checks all 10,184 spanning trees and all ten roots on the refined graph. Among 101,840 possibilities, absolute tree exclusions remove 93,132 and angular bounds remove 436. The remaining 8,272 placements form 4,136 classes under reflection.

For each fan of tetrahedra coned from an octagon corner, every positive-volume tetrahedron contains at least one of the two exterior corners. This gives a shared constraint on how much of the volume can carry each corner. Exactly 293 certificates of this kind exclude 1,323 classes. The 2,813 other classes have individual certificates using actual surface triangulations and the volume-centroid equations. All supporting signs permit zero, so the same contradictions hold when a drawn diagonal lies inside a flat quadrilateral. A fresh extraction completed 145,526 positive-matrix checks beyond the embedded prerequisite.

Extract the archive and run `python -B -S e17dual_octagon_full_check.py` with assertions enabled. The archive has 74,654,112 bytes and SHA-256 `3d5779fcfe17cf4490f28163a3e207d98d25a40b3bdb284a07c196fa44f1169d`. [Standalone integer certificate and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-octagonal-cap-1-exclusion.zip)
