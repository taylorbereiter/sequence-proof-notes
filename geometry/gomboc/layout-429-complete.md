# A seventeen-edge exclusion for layout 429

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**A uniform convex polyhedron with the following face cycles cannot have exactly two equilibrium contacts, one nondegenerate stable face and one nondegenerate unstable corner.** The reference point is its volume centroid. The result holds for every full-dimensional realization of this layout, including arbitrary lengths of its seventeen edges. The five triangles, one quadrilateral and three pentagons are arranged as follows.

```
0 9 1      0 2 9      0 1 3 8 2
1 9 5 4 3  2 8 6 9    3 4 8
4 5 7 6 8  5 9 7      6 7 9
```

The shape is atlas layout 429. The proof tests the displayed incidence pattern. Other polyhedra with the same face sizes can have different incidences.

## Exhausting the choices

In a hypothetical realization, the shadow-pair theorem gives a tree of edges running uphill to the unstable corner and a complementary dual tree directed toward the stable face. An incidental equality can be handled by a small generic linear deformation preserving the incidence pattern and the two nondegenerate contacts. The checker reconstructs both trees from the face cycles. It finds 4,864 spanning trees. The nine-face classification leaves 23,860 corner-and-face assignments. The ten-corner classification and the angular depth tests reduce these to 2,490 rooted trees with 7,036 possible stable-face choices. Both classifications and their integer certificates are included. [Complementary shadow trees](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/shadow-pair.tex)

The checker next verifies 42 existing fan certificates and nine projection masks against the actual face boundaries. This leaves 1,138 rooted trees with 3,222 stable-face choices. The vertex permutation exchanging 0 with 7, 1 with 5, 2 with 6 and 3 with 4 preserves all face cycles up to orientation. The checker applies it to each surviving tree and stable face, verifies that both members have the same admissible choices up to relabeling, and pairs all 1,138 rooted trees into 569 orbits.

## Using the volume centroid

For each candidate, put the volume centroid at the origin. Let \(G_{ij}=x_i\cdot x_j\) be the Gram matrix of its corner vectors, scaled so that the unstable corner has squared radius one. If a tetrahedron \(T\) occupies fraction \(w_T\) of the solid, \(w_TG\) is positive semidefinite. A partition into tetrahedra therefore imposes simultaneous identities

\[
\sum_T w_TG=G,\qquad \sum_T w_T\sum_{i\in T}x_i=0.
\]

The second identity follows because a tetrahedron's centroid is the mean of its four vertices. The verifier takes scalar products with corner vectors. The same four vertices contribute the same matrix in every partition. Oriented volumes on each five-vertex subset supply additional linear identities whenever the necessary signs or planar faces are known.

The verifier builds geometric partitions independently of the coordinates. Removing a vertex with three neighbors cuts off its corner tetrahedron. If the remaining hull has two vertices such that every face contains exactly one of them, fan-triangulate each face containing one vertex and cone those triangles to the other. The resulting tetrahedra fill the hull. Together, the permitted subdivisions on this layout produce 185 distinct partitions using seven or eight tetrahedra, involving 84 different tetrahedra. Their partition-incidence equations have 41 independent rows. Each certificate selects the partitions, rooted face fans or signed tetrahedral relations it uses. It combines their identities with the uphill edge inequalities, including the restrictions on a maximum-slope parent where applicable.

The final computation reconstructs each integer combination. It verifies positive definiteness by integer elimination, bounds all rounding terms and checks that the bound is strictly below the normalized root term. A certificate limited to specified stable faces must cover every face left in its orbit. This covers all coordinates of layout 429 and leaves the general seventeen-edge existence question open.

## Reproduction

Extract the archive and run `python -B -S e17dual_general_whole_check.py 4` with assertions enabled. The optional worker count controls parallel replay. The verifier checks four prerequisite archives by digest, validates their exact proofs, rebuilds the rooted-tree census and checks all 569 physical certificates. Python's standard library suffices. [Complete data and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17e-429-whole-layout.zip)

A fresh extraction verified 562 volume-partition certificates and seven signed simple-corner certificates. They contain 28,810 positive definite integer matrices. The largest certified rounding charge was 31,189,665 out of 10,000,000,000. The archive contains 159,121,784 bytes and has SHA-256 `909857a9dd6d6b779d9f1fc12b84eee285c6c0e1f7b80a98e91f36a326d3b3f6`.
