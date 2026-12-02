# A preserved pentagon must fix a three-valent or five-valent corner

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Suppose a uniform 17-edge polyhedron has just one stable resting face, one unstable corner and no saddle. If a nonidentity symmetry of its layout preserves a pentagonal face, it fixes exactly one corner of that pentagon, and three or five edges meet there.** At that corner exactly one edge is preserved by the symmetry. That edge leads away from the pentagon. The actual resting face and unstable corner may occur anywhere on the solid.

A layout symmetry permutes the corners, edges and faces while preserving which ones meet. Realizations of the same layout may have different lengths and angles. The result covers every convex realization of each excluded layout.

**Every corner fixed by any nonidentity layout symmetry on such a solid has degree at most five.** This second conclusion applies even when the symmetry preserves no pentagon. Nine of the 633 original ten-corner layouts permitted a fixed corner of degree six or more, and the final one was layout 570. There is also no symmetry with exactly two fixed corners, one setwise-fixed edge and three setwise-fixed faces. Exactly ten original layouts permitted that incidence pattern. The last two were 575 and 570.

## Why the last layout matters

A polygon fixed by a layout symmetry carries a symmetry of its boundary cycle. On a pentagon the nonidentity action must be a reflection. The symmetry group order divides four for a 17-edge layout, and fixing the pentagon pointwise would fix an entire corner-edge-face flag. A reflection of a pentagon fixes one boundary corner and exchanges the endpoints of its opposite edge. If this corner has odd degree, the cycle of edges around it also has a unique fixed edge and a unique fixed face. That face is the pentagon. [Group and incidence proof](fixed-pentagon-corners.md)

Thirteen original layouts admitted a preserved pentagon whose fixed corner had degree outside three and five. The earlier census left three. Exact proofs then excluded layouts 575 and 587, leaving 570 with 29 possible assignments. Its pentagon has a four-valent fixed corner. Its four other pentagon corners have degree three. An exterior corner of degree six is also fixed. [Two-layout proof and diagram](ten-case-layout.md)

For each of the 29 remaining assignments we impose the true corner and face tree conditions and the uniform volume-centroid condition. The signs of tetrahedral volumes, linear identities among their moments, and the displacement inequalities for clipped simple corners give a finite system of necessary matrix inequalities. Every convex realization would satisfy this system. The new integer certificates contradict all 29 systems. The census checks the original automorphism groups using both vertex permutations and propagation from incident corner-edge-face flags. [Signed-volume and centroid verification library](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)

An additional two-order integer audit independently checked all 182 matrices for tree 79529, corner 0 and face 8, and all 182 for tree 31401, corner 0 and face 4. It obtained rounding charges of 24,615,370 and 27,863,284 respectively against the allowance of 10,000,000,000.

Applied by themselves, the three complete layout exclusions reduce the 76,544-assignment census to 76,488 assignments on 519 layouts. Of these layouts, 22 admit a symmetry preserving a pentagonal face, accounting for 2,244 assignments. On 18 such layouts a preserved pentagon has its fixed corner of degree three. On six it has degree five. Two layouts permit both, on different pentagons. The census leaves these 22 layouts open. The bounds for the prize problem remain 17 and 278 edges. [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-expanded-joint-census.zip)

## Reproduction

Extract the new archive and run `python -B -S replay.py DIRECTORY --prior` there. Put all four earlier archives in `sources.json` in `DIRECTORY`. The checker replays the 27 preceding assignments on 575 and 587 with their verifier, verifies every new certificate on 570, and enumerates the original symmetry families on the pinned atlas. `excluded.json.gz` records the 29 new marks on layout 570. `symmetries.json` lists all supporting identifiers, faces and fixed corners. [Exact proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-preserved-pentagon-degree.zip)

The 29 new certificates contain 5,278 positive-definite matrices. Their greatest rounding charge is 30,890,737 out of 10,000,000,000. A clean extraction replayed the two preceding layout exclusions and all 29 new cases in 28.2 seconds. The archive contains 13,573,051 bytes. Its SHA-256 is 53d995f002c5a2f5f3333718665ca6459bc95ec0b39569fb09a4d5e5e7a7de76.
