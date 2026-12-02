# Restrictions on the corner trees of a seventeen-edge self-righting polyhedron

Research directed by Taylor Bereiter. Proof development, computational search and exact verification by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** In the canonical maximum-slope corner tree of a homogeneous convex seventeen-edge solid with just one nondegenerate stable face, one nondegenerate unstable corner and no other equilibria, suppose at least two leaves are seven edge steps from the peak. They share a parent. There is exactly one more leaf, and its distance from the peak must be **1 or 7**.

**The resting face must branch as well.** Under the same seven-step condition the stable root has exactly two children in the complementary face tree. After the corner-tree restrictions, only two assignments in the reference census still had a resting face with one child. Those occurred on layouts 72 and 87. The actual perpendicular foot on the resting face excludes both cases, using 31 exact matrices in each. In all 2,591 remaining assignments with two seven-step leaves, the verifier checks the two children directly against the physical face boundaries.

A leaf is a corner at which a route can begin but no route from another corner enters it. The peak is the uniquely unstable corner. The general theorem excludes **9 entire rooted corner-tree shapes**, leaving **34** of the 43 shapes represented in the 99,501-assignment reference atlas. The seven-step statement follows by inspecting the leaf depths and parents of every surviving shape. These conclusions concern the physical tree supplied by the complementary maximum-slope construction. A generic affine perturbation preserves the face layout, centroid transformation and strict equilibria if an incidental derivative vanishes. [Complementary-tree theorem](shadow-pair.tex) · [Frozen 534-layout census](534-layout-census.md)

## Which trees are excluded

Label the ten vertices of each abstract tree consecutively from the peak, numbered 0. The nine entries in the first column are the parents of vertices 1 through 9 in order. This specifies each rooted shape completely.

| Parent labels | Leaf depths | Starting assignments |
|---|---|---:|
| 0, 1, 2, 3, 4, 5, 6, 6, 5 | 6, 7, 7 | 2 |
| 0, 1, 2, 3, 4, 5, 6, 6, 2 | 3, 7, 7 | 10 |
| 0, 1, 2, 3, 4, 5, 6, 5, 8 | 7, 7 | 12 |
| 0, 1, 2, 3, 4, 5, 6, 6, 4 | 5, 7, 7 | 16 |
| 0, 1, 2, 3, 4, 5, 6, 6, 3 | 4, 7, 7 | 17 |
| 0, 1, 2, 3, 4, 5, 6, 5, 1 | 2, 6, 7 | 22 |
| 0, 1, 2, 3, 4, 5, 6, 6, 1 | 2, 7, 7 | 33 |
| 0, 1, 2, 3, 4, 5, 4, 1, 0 | 1, 2, 5, 6 | 35 |
| 0, 1, 2, 3, 4, 5, 6, 7, 5 | 6, 8 | 36 |

The program enumerates every marked physical tree against the starting atlas. It classifies trees by sorting their recursively encoded rooted branches, so vertex names do not affect the class. The table's 183 assignments cover all remaining placements of their respective shapes on the reference atlas. Each certificate fixes the true face cycles and physical tree. When it relies on a particular resting face, the verifier checks that face as well.

The geometric certificates use tetrahedral partitions of the solid, the common uniform volume centroid, and supporting-face comparisons. Each tetrahedron has nonnegative volume. Its volume fraction times the physical Gram matrix is positive semidefinite. Distinct partitions of the same solid have the same mass and centroid. Further tests use the actual resting face's perpendicular foot and the complementary face-tree arrows when specified. Integer multipliers exhibit a contradiction with a positive-semidefinite Gram representation. Every bound required for a particular certificate is rebuilt by its named model. The 182 certificates give **5679 positive definite coefficient matrices**. The largest integer rounding charge is 5482455005 out of a contradiction margin of $10^{10}$. [Facet-foot and corner-partition geometry](physical-and-polar-joint-census.md)

The proofs exclude 185 assignments in the reference atlas including all classes listed above. A separately published theorem excludes a terminal fork on the *face* side, starting from the same atlas. Their two bit lists intersect in 0 assignments and their union has 211. [Five possible face trees](five-polar-trees-at-seventeen-edges.md)

## Reproduction

Extract the archive and run `python -B -S replay.py`. The script authenticates its embedded face-tree dependency and reference census, matches the physical sources to the original corners and faces, checks strict matrix positivity in both pivot orders, and regenerates every surviving tree class. Add `--prior` to run the embedded face-tree proof as well. The included per-layout bit list is suitable for exact union with subsequent proofs. [Proof archive and mask](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-rare-corner-trees-at-seventeen-edges.zip)
