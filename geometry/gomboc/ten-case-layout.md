# A single possible layout for a preserved pentagon with a four-valent fixed corner

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**If a 17-edge Gömböcedron has a symmetry of its layout that preserves a pentagon, its fixed corner on that pentagon has degree three or five, with just one possible layout exception. In the exception, layout 570, it has degree four and every other corner of the pentagon has degree three.** This conclusion allows the actual stable resting face and unstable corner to occur anywhere. Every convex realization of an excluded layout is covered.

An automorphism of a polyhedral layout preserves which corners belong to each edge and face. The unique nonidentity automorphism, if one exists for a 17-edge candidate, acts by reflection on any pentagon it preserves. There is exactly one fixed corner on that pentagon. The incidence cycle around a fixed corner of odd degree then has exactly one preserved edge leading away from the pentagon. The earlier classification checked all 633 ten-corner layouts and found thirteen permitting a symmetry-fixed corner on a preserved pentagon with degree outside three and five. [Pentagon classification and contact theorem](fixed-pentagon-corners.md)

Only three of those thirteen layouts allow the symmetry to fix at least three corners anywhere on the layout. They are 486, 489 and 587. The starting census had already excluded the first two. Layout 587 has one pentagon, five quadrilaterals, three triangles and one nonidentity automorphism. It fixes four vertices, including the corner of degree four in the pentagon. At the starting cutoff ten distinct joint assignments remained on layout 587. We rule out every one. [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-expanded-joint-census.zip)

A second complete family consists of the six layouts 306, 486, 514, 575, 587, 632. In each of them a symmetry preserves a pentagon, its fixed corner has degree outside three and five, and at least one other pentagon corner has degree greater than three. Four of those layouts had already been eliminated. The two whole-layout exclusions here rule out the other two. Hence if a preserved pentagon has fixed corner of degree outside three and five, all four other pentagon corners must be simple, with three incident edges each. Only layout 570 still meets this exceptional description. It has a fixed corner of degree four. Its only other fixed corner lies outside the pentagon and has six incident edges. Its faces are three triangles, five quadrilaterals and the pentagon.

| Layout | Starting assignments | Excluded | Remaining |
|---:|---:|---:|---:|
| 587 | 10 | 10 | 0 |
| 575 | 17 | 17 | 0 |

A joint assignment specifies two trees on the physical edges of a possible solid. One tree leads from every corner to the unique unstable corner. The complementary tree on the faces leads to the unique resting face. The certificates enforce both choices at the same volume centroid. They use the orientations of tetrahedra, their linear volume identities, and the centroid displacements obtained by cutting off simple corners. Every authentic realization would give positive semidefinite matrices satisfying those constraints. The checker reconstructs an integer-weighted contradiction for each assignment and checks strict positive definiteness and its rounding allowance. [Centroid displacement](simple-corner-centroid.md) · [Geometry verification library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)

Relative to the published 76,544-assignment baseline, this archive removes 27 assignments and 2 whole layouts. It leaves 76,517 assignments on 520 layouts when applied by itself. The prize bounds remain 17 and 278 edges.

## Reproduction

Extract the new ZIP and run `python -B -S replay.py DIRECTORY`, where `DIRECTORY` contains the three earlier archives in `sources.json`. The checker binds each certificate to the exact original layout, tree, peak and resting face, checks the full remaining case list and enumerates the relevant incidence-preserving symmetries across the original atlas. The file `three-layouts.png` shows the three original edge graphs side by side. The lengths in the drawings solely indicate how the edges connect. [New proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-case-layout.zip) · [Pentagon checker and source](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-fixed-pentagon-corners.zip)

A fresh extraction verified all 27 certificates and 4,954 positive-definite matrices. The greatest rounding charge was 33,455,005 out of 10,000,000,000. The archive contains 14,025,876 bytes. Its SHA-256 is 3e70fb9fe690d359a5007f9f403a35ffa797e003711b5b505413e9f377ebeb67.
