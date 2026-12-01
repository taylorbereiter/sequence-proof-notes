# The seventeen-edge layout whose three-corner deletions leave pentagonal bipyramids

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**No full-dimensional uniform convex polyhedron with the face cycles below has exactly two equilibrium contacts consisting of one nondegenerate stable face and one nondegenerate unstable corner.** The statement covers all coordinates realizing the layout, every choice of its unstable corner and every choice of stable face. Equilibria are measured about the volume centroid. This excludes one entire combinatorial layout from the seventeen-edge Gömböc search. Other seventeen-edge layouts remain open.

```
6 8 7       6 9 8       0 6 7
1 7 8 2     2 8 9 3     0 4 9 6
0 7 1 5 4   1 2 3 5     3 9 4 5
```

In the ten-vertex atlas this is layout 502. Its three independent triples of simple corners are (0,1,3), (0,2,5) and (1,3,4). Removing any of them leaves seven vertices with the incidence pattern of a pentagonal bipyramid. The earlier core census identified 502 as the sole remaining layout for which no sequence of simple-corner removals reaches a tetrahedron or an octahedron. **Every remaining seventeen-edge candidate now admits such a sequence.** The terminal tetrahedra and octahedra describe the face connections and permit arbitrary convex realizations. The earlier marked-corner exclusion covered corner 6. The certificate here checks all ten corners from the same numbered face list. [Corner-core census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seventeen-edge-corner-cores.md) · [Earlier proof for corner 6](https://github.com/taylorbereiter/sequence-proof-notes/blob/32716147fb4d268410f20275c4cecddece4d0124/geometry/gomboc/layout-502-three-triangle-corner.md)

## Enumeration

In a hypothetical realization every corner except the unique unstable one can choose an incident edge along which the initial radial derivative is nonnegative. Its terminal corner is strictly farther from the centroid. The shadow-pair theorem provides compatible primal and polar trees with complementary edges. If an incidental derivative vanishes, an arbitrarily small generic invertible linear transformation preserves the face cycles, the centroid relation and the two nondegenerate equilibrium contacts. The perturbed realization therefore supplies an assignment for the same layout. The checker enumerates all 5,896 spanning trees, all ten primal roots and all nine polar roots. It forms the polar tree directly on the nine faces by taking the eight complementary edges. The exact nine-vertex polar classification leaves 36,750 root pairs. The exact ten-vertex primal classification and angular bounds on a fan from the unstable corner leave 4,760 rooted trees with 14,280 possible root pairs. The certificates and their verifiers for both classifications are included in the archive.

The verifier matches 41 ordinary fan certificates and nine angular projection masks in canonical tree coordinates. It checks that each physical polygon admits the asserted triangulation. This leaves 2,112 rooted trees with 6,267 stable-face choices, determined anew from the face cycles during replay.

## The geometric certificates

Let the centered corner vectors be \(x_i\) and normalize their Gram matrix \(G_{ij}=x_i\cdot x_j\) by the squared radius of the designated unstable corner. Its diagonal is at most one. If a physical tetrahedron has relative volume \(w\), the matrix \(wG\) is positive semidefinite. For every tetrahedral partition of the solid, uniform volume density gives

\[
\sum_T w_T=1,\qquad \sum_T w_T\sum_{v\in T}x_v=0.
\]

Each of the three independent corner deletions supplies a disjoint decomposition into its seven-vertex core and three corner tetrahedra. Coning the core from each retained vertex yields 18 distinct physical partitions across the three choices. Matrix copies of common tetrahedral volumes agree across partitions. On five physical points the alternating four-point affine determinants give further exact volume and first-moment identities. These, together with oriented boundary faces, prescribe the signs used in the certificates even when optional interior tetrahedra flatten.

The direct proofs use these identities, the inequalities of the rooted trees and, where specified, bounds for volumes omitted on deleting corners or retaining subtrees. The archive includes the underlying arguments, exact prerequisite data and standard-library arithmetic. Conditional stable-face choices are separately matched against the enumeration. Each final integer combination checks positivity by fraction-free elimination and bounds its total rounding error by less than the normalized root radius term. The calculation covers every residual placement, including each true stable-face choice left by the tree tests.

## Reproduction

Extract the archive and run `python -B -S e17dual_502_all_check.py`. An optional positive integer sets the number of worker processes for the 2,112 final certificates. The program verifies the digests of the four embedded prerequisites, extracts and replays them, reconstructs the full census and checks each exact certificate. Run Python with assertions enabled. [Complete data and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17e-502-whole-layout.zip)

The fresh extraction verified 529 corner-partition certificates, 1,143 signed simple-corner certificates and 440 signed connected-core certificates. Together they contain 254,203 physical positive definite integer matrices. The largest certified residual was 9,918,142,122 out of 10,000,000,000. The 41 ordinary transfer proofs separately verified 3,229 positive definite matrices. The archive contains 1,003,203,414 bytes and has SHA-256 `31ea91a624430d2480cf25950ed9044cbe6e03d9b92f4fb9c3b6b187bdbb5815`.
