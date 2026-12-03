# Nine rooted triangulations exclude 2,938 configurations of seventeen-edge polyhedra

Research directed by Taylor Bereiter. Mathematical development and internal computational verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

A candidate here is a homogeneous convex three-dimensional polyhedron with ten vertices, seventeen edges, one stable and one unstable equilibrium in the nondegenerate prize class. Distances use its actual volume centroid. A mark chooses an atlas layout, a physical tree of nine uphill edges, its proposed unstable corner, and its proposed resting face. We exclude every admissible seventeen-edge coarsening of each of nine specified rooted triangulations. The result holds for every choice of resting face on those rooted layouts.

Of the 60,005 marks in the input census, 2,938 match at least one of the nine families, on 423 layouts. The resulting ledger contains 57,067 marks on 37,967 distinct rooted physical trees. All 510 layouts represented at the start still have at least one open assignment. Across the original 633-layout atlas, including cases already covered in earlier rounds, the nine theorems apply to 3,103 distinct physical root-and-tree labels on 580 layouts. The edge bound remains 17–278. [Input census and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shared-apex-census.zip)

## Choosing the test

We fixed the nine targets before testing any of them. On four specified triangulations, we assembled the starting marks for each rooted tree, accounting for all physical and host automorphisms. We omitted thirteen earlier tested entries up to the corresponding host's automorphisms, and retained candidates covering more than 150 marks. At each of nine steps we took the candidate covering the most additional marks, breaking ties by increasing host number, tree bitmask, then root. The favorable reach is a feature of this selection. The experiment measures discovery costs for these high-reuse families.

## The geometric partition

A triangulation of ten corners has 24 edges. To obtain a seventeen-edge physical layout retaining all nine tree edges, exactly seven of the other fifteen edges must be erased. Every erased edge lies inside a physical polygonal facet. For a class of possible physical masks, keep the union of their edges. The regions bounded by this common graph are each contained in a true facet for every member. On each member the retained fine edges may still include flat diagonals. A certificate on the common graph therefore covers every physical member whose edge mask is contained in it. The proof checker reconstructs the intermediate cyclic face walks and unsuppressed tree after each such merge.

This partition adds real geometric information. For example, if a diagonal is absent for an entire branch, all vertices of the merged subpolygon lie on a common support plane. The corresponding four-point volumes vanish. Strict signs use the nine actual tree edges, edges forced by degree three, and the cyclic order around true extreme vertices. A fine edge through a vertex intersects a convex vertex figure on its perimeter. Three collinear perimeter points lie on one side. If each possible arc that contains the three has a genuine polygon corner in its relative interior, their oriented area is nonzero. The established signed-volume checker also uses oriented fan volume sums, their exact first moments, Grassmann–Plücker sign propagation, tree comparisons and simple-corner deletion identities. [Shared signed-volume proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/shared-layout-signed-volumes.md)

## Support information without designating a resting face

Write xᵢ for the ten corner vectors from the volume centroid, R for the radius of the farthest corner, and r for the minimum distance from the centroid to a true facet plane. The published necessary conditions give R/r < 41/2 and 10‖Σxᵢ‖² > Σ‖xᵢ‖². In particular each squared vertex radius is at least 4R²/1681. These are hypotheses justified for the target equilibrium problem. [Seventeen-edge aspect bound](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seventeen-edge-radius-20-5.md) · [Ten-corner mean displacement](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/ten-percent-centroid.md)

For a fine face with k vertices, take its outward unit normal n and support number d. Each vertex on that face has projection d, so the squared norm of their sum is at least k²d². The support slacks d−n·xᵢ are nonnegative. Partition the polyhedron into tetrahedra whose vertices are original corners. On each tetrahedron the average slack is the sum of its four corner slacks divided by four. That sum cannot exceed the sum over all ten vertices. The volume mean slack is d, hence the total slack is at least 4d. The vector k times the sum of the outside vertices minus (10−k) times the sum of the face vertices projects to minus k times the total slack. Its squared norm is at least 16k²d². Substituting d≥r>2R/41 yields the coefficients 4k²/1681 and 64k²/1681 in the checker. Squared norms are linear in Gram entries. Each inequality remains valid after multiplication by any of the nonnegative physical volume weights in the model.

One unsplit surface produced a certificate directly. For the other eight the proof uses common coarser surfaces. Four optional unsplit probes added centroid determinant coordinates and produced no proof. A numerical timeout, approximate infeasibility or soft failure contributes zero exclusions. For every accepted source the arithmetic replayer reconstructs all coefficients from its declared surface and tree, checks positive definiteness with forward and reverse integer pivot order, and verifies that the reconstruction error is strictly below 10¹⁰.

## What the experiment cost

The 86 timed solves used 2,794.122 worker CPU seconds (46.57 minutes). The solver workers ran concurrently, with 12 minutes 28 seconds between the approximate first start and last finish. The single-worker median across all attempts was 39.18 CPU seconds. Nine unsplit trials used 98.796 CPU seconds and one produced a valid certificate. Of 73 geometrically restricted trials, 63 produced certificates in 2,680.264 total CPU seconds. Four exploratory origin-coordinate trials used 15.062 CPU seconds. A greedy cover retained 58 of the 64 accepted certificates; the final arithmetic verification checks 7,814 matrices in two pivot orders with maximum charged error 9,030,533,387. The timing record includes successful redundant trials and all failures.

| Host | Tree mask | Peak | Legal coarsenings | Retained certificates | Marks on input | Additional marks in order |
|---:|---:|---:|---:|---:|---:|---:|
| 178 | 1379236 | 6 | 209 | 11 | 370 | 370 |
| 197 | 723761 | 5 | 589 | 7 | 342 | 342 |
| 197 | 2755524 | 5 | 187 | 7 | 337 | 337 |
| 197 | 2755524 | 6 | 187 | 7 | 333 | 333 |
| 178 | 9249097 | 6 | 238 | 5 | 340 | 329 |
| 197 | 723761 | 4 | 589 | 7 | 329 | 329 |
| 197 | 618002 | 1 | 174 | 7 | 315 | 309 |
| 41 | 478260 | 8 | 200 | 1 | 330 | 295 |
| 197 | 2755409 | 5 | 528 | 6 | 329 | 294 |

## Reproduction

Extract this archive into an empty directory. Standard Python suffices.

    python -I -B -S prespec.py
    python -I -B -S replay.py

The first program reconstructs the greedy selection. The second enumerates every seven-edge deletion retaining each rooted tree, tests three-connectivity, recomputes all facial cycles, identifies the labeled atlas graph and checks all its automorphisms. It verifies exact integer certificates for the complete input-independent coarsening lists. It then intersects all resulting physical rooted labels with the included SHA-pinned 60,005-mark input and checks the exact delta and filtered ledger. The nine families and all their target bindings are in selection.json.gz and unreduced-targets.json.gz. The input, exclusions and survivors store physical tree mask, unstable vertex and resting-face bits by layout. The full arithmetic and timing tables are in source-arithmetic.json and all-timings.json. Worker CPU covers model assembly, solver work and exact verification per timed attempt. Timings omit selection, standalone recount, and ZIP operations. [Exact proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-shared-root-families.zip)
