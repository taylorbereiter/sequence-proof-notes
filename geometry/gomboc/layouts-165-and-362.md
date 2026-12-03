# Two 17-edge layouts tested with three added face diagonals

Research directed by Taylor Bereiter. Mathematical development and internal computational verification by OpenAI Codex. December 2026. External mathematical review is pending.

Of 55,922 surviving assignments, exact certificates rule out 1,142 on 258 layouts. The updated census contains 54,780 assignments on 506 layouts. All 40 assignments on each of layouts 165 and 362 are excluded.

Here a layout specifies which true corners, edges and faces meet. An assignment proposes a tree of edges pointing uphill toward the sole unstable corner and designates a candidate resting face. The hypotheses are convexity, uniform density, ten vertices, seventeen edges and exactly one stable and one unstable equilibrium about the volume centroid. Exhaustion of a physical layout rules out every realization of that layout under these hypotheses. The minimum-edge prize question remains open.

## Choice of layouts and families

We ranked all 508 surviving layouts by the number of remaining assignments and broke ties by layout ID. Layouts 165 and 362 came first. Their 40 assignments use 35 and 34 distinct rooted physical trees, respectively. We first considered inserting two diagonals into faces. We chose the rooted refinements greedily by uncovered target assignments, then assignments throughout the atlas. With two diagonals this procedure proposes 59 families covering 586 assignments on 140 layouts. We then tried every valid third diagonal in each chosen surface, preferring fresh target assignments, fresh assignments overall and fresh layouts in that order. The selection uses no numerical solver output.

The preceding two-diagonal proof for layouts 145 and 284 supplies the input ledger. Its SHA-256 is `de80a0c172d06d7f4aea61e6a147e670cee4e88c57b30fbbb5a4b148888ef451` for the compressed ledger and `fa09adab54e381a8e8631cf63e3f9b079a22a7b537bfcdb8f1cdd74eb2608164` for the preceding archive.

The two selected layouts have different face sizes. Layout 165 has five triangles, two quadrilaterals, one pentagon and one hexagon. Layout 362 has five triangles, one quadrilateral and three pentagons. The atlas file identifies the complete incidences in each case.

## How one certificate covers multiple layouts

In any realization of a compatible physical layout, the inserted edges lie inside flat faces. The refined surface therefore represents the same solid and the same volume centroid. We enumerate the 17-edge, three-connected spanning graphs obtainable by erasing non-tree edges from the refined surface. Every such graph is matched to the atlas under every possible labeling. The intersection of their retained-edge masks gives the edges that must be physical in all realizations of the family.

If all edges of a refined polygon are retained in that intersection, the polygon is a whole physical facet. An interior merger with any neighboring polygon would erase a boundary edge. Each triple of its distinct extreme vertices spans its true supporting plane, and every other corner is strictly on the solid side. For uncertain mergers the corresponding inequalities admit equality. At each vertex the cyclic link is a convex plane polygon, possibly with intermediate points on its sides. Three link points can be collinear only if the interval between the two outer points contains no strict physical corner. These two tests provide uniform signs for oriented tetrahedral volumes. The checker propagates necessary signs through alternating affine dependence and the Grassmann–Plücker relation and allows flat tetrahedra wherever a merger permits them.

For the physical vertices measured from the true centroid, multiplying the vertex Gram matrix by a normalized nonnegative tetrahedral volume gives a positive semidefinite matrix. Contradictions use the centroid equation, orientation and ascent comparisons. The smaller models retain only a subset of the verified matrices and inequalities, so a contradiction in them applies to the full model. Optional simple-corner deletion constraints concern only vertices of degree three even in the refinement. Every physical graph has degree at least three, so all their incident edges are genuine. The published upstream signed-volume model supplies the size, opposition and centroid-shift results. [Signed-volume model and reference proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-shared-root-families.zip)

The packet contains 60 certificates, including proofs on 58 of the 58 proposed three-diagonal rooted surfaces. The proposed surfaces cover up to 1142 live assignments across 258 layouts. The proved sources bind to 1,774 distinct combinations of physical layout, labeled ascent tree and peak in the original atlas. Both pivot orders pass on 8,810 positive matrices. The largest integer residual is 8,207,914,428 against a common denominator of 10,000,000,000. Timed native searches consumed a combined 34.7 worker CPU minutes. The independent graph-only replay checks every assignment removed.

Two initially unsuccessful three-diagonal searches were repaired by changing the vertex labels in the determinant calculation. Relabeling changes the numerical linear system while preserving the geometry. The exact checker maps both relabeled certificates back to their original rooted surfaces. The archive also retains separate certificates for the narrower two-diagonal families on those two cases. Their overlapping assignments are counted once.

In these selected systems the intact-facet rule produced the same weak volume signs as the earlier link rule after propagation. The exclusion comes from selecting shared refinements and checking their signed-volume systems.

## Reproduction

Extract this archive into a fresh directory and run these commands with standard Python.

    python -I -B -S choose.py
    python -I -B -S route.py
    python -I -B -S check_layout.py
    python -I -B -S graph_check.py

The arithmetic checker reconstructs every constraint and checks the exact integer residual and positive definiteness using both pivot orders. Its layout assignments are checked independently by another implementation using direct graph isomorphisms with explicit vertex bijections. Three-connected planar graphs have unique spherical embeddings up to reflection. The input ledger is reproduced verbatim and authenticated by SHA-256. The packet also supplies the exact removed and remaining assignments, and the digest of the sorted remaining four-tuples.

[Download the proof archive and exact checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-three-diagonal-layouts-165-362.zip)
