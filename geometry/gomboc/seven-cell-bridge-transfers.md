# One tetrahedral partition excludes rooted trees on 160 layouts

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

The same seven tetrahedra occur as a volume partition on 160 ten-corner, seventeen-edge layouts. For each of 29 specific rooted uphill trees on the partition, **no uniform convex realization with a unique unstable corner can have the designated tree with that root**. The included bijections place each tree on genuine edges of each of the 160 layouts. This rules out 4,640 distinct assignments of a layout, a tree and its unstable corner. A layout can still have other choices of tree and root.

The common tetrahedra, in template coordinates, are

```
0359  1469  2678  3579  4689  5789  6789
```

Here `0359` denotes the four corners 0, 3, 5 and 9. The verifier maps these corners into each true face list and reconstructs the partition by successively cutting off three-valent corners. The six faces shared by adjacent cells are internal triangular interfaces. The tetrahedra have no interior edges, so every edge of each interface lies on the solid boundary. The plane of such a triangle cuts the solid in exactly that triangle. A supporting plane through each edge gives one of the three halfplanes defining the triangle within its plane. [Geometric partition and section theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/c9e6ddec9ecf468cac582ce623be65bcd818ecc0/geometry/gomboc/optimal-volume-templates.md)

If \(x,y\) are the opposite vertices of two cells meeting at the interface \(abc\), then the segment \(xy\) crosses \(abc\). The union of the two cells is convex. The three tetrahedra on \(xy\) and the respective edges \(ab,bc,ca\) fill the same union, with disjoint interiors whenever they have positive volume. If the crossing lies on an edge, the tetrahedron on that edge has zero volume. This gives six alternative volume partitions that remain valid when the template is drawn on the true polygonal faces. There is also a boundary fan from the marked root, allowing flat cells. The verifier derives the weak signs required for these partitions from their oriented faces.

Set the centroid to zero and write \(G\) for the Gram matrix of the ten corner vectors. Each tetrahedron \(T\) with volume fraction \(w_T\) supplies the positive semidefinite matrix \(w_TG\). Every partition gives \(\sum w_TG=G\) and \(\sum w_T\sum_{i\in T}x_i=0\). Along each tree edge the chosen parent's initial radial derivative is nonnegative. If a different parent would produce one of the 673 previously excluded ten-corner rooted shapes, that comparison has the opposite weak sign. The geometric hypotheses concern the centered physical corners throughout. In particular the 29 contradictions require no particular stable face. [Ten-corner tree classification](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/primal-coupled-673.md)

The 29 certificates verify 974 positive definite integer matrices. The largest total rounding charge is 854 out of 10,000,000,000. For comparison with one precisely defined earlier stage of the search, the checker replays 494 ordinary fan entries, 31 angular projection masks, the tree-shape prerequisites and the depth test. **2,599 of the 4,640 rooted assignments survive those tests**, with 11,146 remaining choices of stable face. Other layout-specific geometric proofs can overlap this count. Each source, each bijection and the precise list of surviving assignments is included. The complete exclusions of layouts 429 and others apply separate proofs to their remaining assignments.

Extract the archive and run `python -B -S e17dual_bridge_collection_check.py` with assertions enabled. Only the Python standard library is required. [Complete certificates and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seven-cell-bridge-transfers.zip)

A fresh extraction reproduced all counts above. The archive contains 19,907,868 bytes and has SHA-256 `95629817b8a1003fd2d5b2e6edc7ff6a4af3df05c5431266d25881dd3fe1c4c3`.
