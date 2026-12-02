# Seventeen edges, with 84,938 assignments remaining

Research directed by Taylor Bereiter with proof development, computation and exact replay by OpenAI Codex. December 3, 2026. External mathematical review is pending.

**This round rules out 9,146 more assignments at 17 edges.** Every one of the 526 previously surviving face layouts still has at least one assignment. An assignment specifies a corner tree, its unstable root, and the stable root of the complementary face tree. We now have 84,938 assignments using 114 pairs of tree shapes, down from 94,084 assignments and 126 pairs. The separate counts remain 34 corner-tree shapes and five face-tree shapes. The project bounds on the minimum remain **17 through 278 edges**. [Previous census](526-layout-shape-census.md)

| Geometric test | Assignments excluded on the starting census | Additional after the preceding rows |
|---|---:|---:|
| Polygon diagonal crossings, cyclic corner neighborhoods and shared edge weights | 8,263 | 8,263 |
| Face paths through all nine faces and their associated checks | 623 | 623 |
| Involutions that fix at least five faces | 277 | 260 |
| **Combined** | | **9,146** |

If the chosen face route from the resting face visits every face in sequence, every corner must also lie on a single tree path, and the unstable corner has at least two edges of that path on either side. For another family, the position of a particular diagonal crossing is forced into the far half of both diagonals. Three of the four regions cut out by the midpoints have been rigorously excluded. These constraints help direct a coordinate search even when it cannot yet eliminate a whole layout. [Path theorem](paired-hamilton-paths.md) · [Edge weights and diagonal theorem](polygon-edge-weights.md) · [Involution tests](majority-face-involutions.md)

At the other end of the interval, a new exact 278-edge example retains its one stable and one unstable equilibrium while shortening a particular edge by **22.34%** relative to the mean change of its 278 corresponding edges. Eleven tested constructions with 275 to 277 edges still had one surplus stable or unstable equilibrium. [Edge compression and exact endpoint coordinates](278-edge-compression.md)

The joint recount checks the four source archive digests, recomputes the union, matches every marked assignment to its two rooted trees and records the counts for every starting layout. The archive includes the remaining assignments, all 114 shape pairs and the replay code. [Combined census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-polygon-path-census.zip)

The proof archive has SHA-256 `5c1204c05d648c707e034d0a3c2aa1b94a1ca36a4222f9e93e635cb047a3cb09`.
