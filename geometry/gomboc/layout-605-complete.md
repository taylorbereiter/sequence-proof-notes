# A seventeen-edge exclusion for layout 605

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**No full-dimensional uniform convex realization of the face cycles below has exactly two equilibrium contacts, one nondegenerate stable face and one nondegenerate unstable corner, about its volume centroid.** In this layout the two pentagonal faces share edge 3–4. Four triangles and three quadrilaterals complete the boundary.

```
0 1 8       0 2 9 1    0 8 4 3 2
1 9 5 8     2 3 9      3 4 6 7 9
4 8 6       5 7 6 8    5 9 7
```

The result covers this one incidence type, numbered 605 in the ten-vertex atlas. The claim allows arbitrary face shapes and edge lengths consistent with the displayed incidences. Other types remain eligible for a seventeen-edge example.

## The finite set to check

The complementary shadow-tree theorem assigns to any candidate realization a tree on corners leading to the unstable corner and a complementary dual tree on faces leading to the stable face. Incidental zero derivatives can be handled by a small generic linear deformation preserving the face incidences, the uniform centroid relation and the two nondegenerate equilibria. The verifier rebuilds both trees from the displayed boundary. [Complementary shadow trees](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/shadow-pair.tex)

There are 5,236 possible spanning trees and nine choices for the stable face of their complementary trees. Checking the previously proved polar tree classification leaves 26,320 assignments of a spanning tree, an unstable corner and a stable face. The primal tree classification and angular tests on fans from the root leave 2,750 rooted trees and 7,668 stable-face choices. The verifier then replays 45 portable fan certificates and seven angular projection masks. It tests each match against the true polygonal boundaries before applying it. This leaves 1,222 rooted trees and 3,212 stable-face choices.

The permutation exchanging 0 with 7, 1 with 5, 2 with 6, 3 with 4 and 8 with 9 preserves the boundary. The verifier checks its action on every residual tree, its root and all its admissible stable faces. This partitions the 1,222 rooted cases into 611 pairs and provides a relabeling for every certificate.

## From the face cycles to volume constraints

Cutting off any vertex with three incident edges leaves the convex hull of the remaining vertices and a tetrahedron on that vertex and its three neighbors. A terminal hull can also be filled from two vertices when every face contains exactly one of them. Draw the boundary fans from one vertex on its incident polygons, then cone their triangles to the other. Repeating these operations on the given face cycles yields 33 partitions using seven tetrahedra and 99 using eight. In total they use 73 distinct tetrahedra. Their partition-incidence rows have rank 35. [Geometric partition theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/c9e6ddec9ecf468cac582ce623be65bcd818ecc0/geometry/gomboc/optimal-volume-templates.md)

Put the centroid at the origin, write \(x_i\) for corner vectors and form their Gram matrix \(G\), normalized by the squared radius of the designated unstable corner. For each tetrahedron \(T\) of volume fraction \(w_T\), the matrix \(w_TG\) is positive semidefinite. Every partition supplies \(\sum_Tw_TG=G\) and \(\sum_Tw_T\sum_{i\in T}x_i=0\). The second equation uses the mean of four vertices as the centroid of a tetrahedron. Different partitions share the same matrix for a common tetrahedron.

The verifier combines these facts, inequalities along the tree edges and, when selected, signs of physical tetrahedral volumes and identities from affine dependence of five points. The inequalities for a canonical choice of uphill parents are derived from the physical face cycles. For each certificate the verifier reconstructs the integer linear combination, tests positive definiteness by integer elimination and checks that the aggregate rounding error lies below the normalized root term. Any conditional stable-face restriction is matched against the faces left by the enumeration.

## Reproduction

Extract the archive and run `python -B -S e17dual_general_whole_check.py 4` with assertions enabled. The optional worker count controls parallel verification. The program checks the digests and proofs of four prerequisite archives, rebuilds the enumeration and verifies all 611 physical certificates using the Python standard library. [Complete data and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17e-605-whole-layout.zip)

A fresh extraction verified 593 volume-partition certificates and 18 signed simple-corner certificates, with 31,808 positive definite integer matrices. The largest certified rounding charge was 31,558,046 out of 10,000,000,000. The archive contains 171,690,483 bytes and has SHA-256 `4bd1ce1c637e6631b980ad912dfe9c7cb2c03d824309bb77d3439e760b0f91a6`.
