# Removing one face from the 278-edge construction

Research directed by Taylor Bereiter with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Of all 280 ways to remove one defining face or one corner from the specified 278-edge solid, 172 reduce the number of edges. None of those 172 resulting shapes can have just one nondegenerate stable face and one nondegenerate unstable corner under any invertible affine transformation. Each test uses the solid’s own uniform volume centroid. This rules out every single edge-saving deletion followed by arbitrary stretching or shearing. Moving individual walls gives additional possibilities. [Complete affine certificates and two replay checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-all-edge-saving-single-affine-orbits.zip)

Deleting any single defining halfspace from our 278-edge rational polyhedron leaves a bounded homogeneous polyhedron with excess equilibria. All 128 single deletions were checked exactly. Eleven leave just one extra stable face or unstable corner, together with one saddle. Two of these have 277 edges and one extra stable face. The other nine have 275 or 276 edges and one extra unstable vertex.

We tested the minimum-added-volume criterion used by Alec Jacobson for progressive hull simplification. In our numerical volume ranking, removing face 110 (zero based) adds about 0.00000649% to the volume. The result has exactly 275 edges, one stable face, one saddle, and two unstable corners. Removing faces 76 and 110 together gives 272 edges, one stable face, two saddles, and three unstable corners. Both sets of equilibrium counts are exact. The volume ranking is numerical. [Jacobson’s paper](https://doi.org/10.1111/cgf.70518)

The search also screened 157 pairs of removals selected by small added mass or nearly opposing shifts of the centroid. We screened 172 outward positions where a translated face crosses a vertex and 300 intermediate positions. None of those numerical proposals improved the 278-edge bound. The intermediate positions sample a continuum of wall positions.

The archive contains the starting solid, a report for all 128 single removals and the specified double removal, and an exact all-pairs verifier. For each deletion it enumerates the genuine edges again, recomputes the centroid by tetrahedral integration, and tests supporting contacts on faces, edges and corners. Run `python -B replay_face_deletions.py E278.json exact-single-face-deletions.json` with NumPy installed. The two numerical experiments additionally require SciPy. [Coordinates, experiments and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-face-removal-census.zip)

For all eleven single-deletion near misses and nine subsequent slides, a second verifier tests how far the reference point can move while at least two stable faces or at least two unstable corners persist. Write R for the body's farthest vertex distance from its uniform volume centroid. For deletion 24, two corners remain strictly unstable for every interior point within 0.031684 R of that centroid. After a slide along an edge of the solid, the corresponding certificate gives 0.014962 R. After a slide along an edge of the polar of the original deletion, it gives 0.008222 R. Both modifications have 277 edges and a surplus unstable corner. The proof gives necessary displacements for each fixed shape. The checker integrates each true centroid and verifies that two features keep their strict supporting conditions everywhere in the stated ball. [Twenty solids, proof and complete replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-20-centroid-repair-radii.zip)

## All two-step removals

Starting from the published 278-edge coordinates, we removed every possible pair of faces, every pair of vertices and every mixed pair in both orders. Each step operates on the resulting hull, including any features just created. For two faces or two vertices the order has the same result, so the table counts unordered pairs in those two rows. Each resulting solid uses its own uniform volume centroid.

| Operations | Cases | Cases with fewer than 278 edges | Qualifying cases |
|---|---:|---:|---:|
| Remove two faces | 8,128 | 7,016 | 0 |
| Remove two vertices | 11,476 | 8,350 | 0 |
| Remove a face and then a vertex | 19,444 | 15,597 | 18 |
| Remove a vertex and then a face | 19,507 | 15,535 | 52 |

Of the 58,555 cases, 68 recover the original shape with exactly the same supporting planes. Two give distinct 279-edge solids. None gives a smaller qualifying example. Every single vertex removal also fails. A face removal drops its supporting inequality. A vertex removal takes the convex hull of all remaining vertices. The census leaves 37 cases below 278 edges with just one extra resting face or unstable corner. Among them, a 274-edge shape has one unstable corner and two stable faces. Two other 274-edge cases have one stable face and two unstable corners. [Starting coordinates, counts and complete replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-removal-census.zip)

A later calculation shows why the smallest one-corner displacement can underestimate the obstacle to repair. On a refined 277-edge shape, an adjacent corner can take over. Even a reference-point shift of 26% of the outer radius cannot produce both required counts there. [Exact center regions and geometric deformations](centers-and-clusters.md)
