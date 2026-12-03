# Two equilibrium assignments eliminated by their last possible highest corners

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Consider a hypothetical uniform 17-edge polyhedron with one stable face, one unstable corner and nondegenerate equilibria. Two marked arrangements in the 61,590-assignment census are impossible for every realization. On layout 240 the excluded physical tree mask is 109457, with unstable corner 2 and stable face 5. On layout 424 it is 46561, with unstable corner 7 and stable face 4. Both layouts have other assignments remaining.

Both trees have physical branches of seven and two steps from the unstable corner. The complementary face trees have branches of seven and one from the stable face. When a proposed solid stands on its stable face, some physical corner must reach the greatest height. The previously published seven-step wall theorem restricts that corner to walls 6 or 7, with a possible exception only for a five-wall roof above the stated height threshold. In the exceptional case every triangulation of the cyclic set of incident polar walls must contain a triangle of type 235, 245 or 345. All labels here refer to the canonical wall path. The checker allows the full exception unconditionally. [Seven-step wall theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/75c598301bbba49df1ca7f2bb4a4f26856c48e31/geometry/gomboc/seven-arm-highest-contact.md)

The physical numbering in the following table is the canonical preorder of the two-branch corner tree, starting at the unstable corner. The actual atlas vertex numbers appear in the last column.

| Layout | Stable-face rim in physical tree order | Only possible highest corners in physical tree order | Atlas vertex numbers |
|---|---|---|---|
| 240 | 0, 1, 2, 4, 5 | 3, 6 | 6, 9 |
| 424 | 0, 2, 3, 4, 5 | 6 | 9 |

For example, on layout 240 an additional off-base corner has cyclic polar wall order 3, 4, 5, 1. Removing wall 5 as an ear gives triangles 145 and 134. Neither can carry the exceptional contact. On layout 424 the triangle 458 at the other wall-5 corner also fails this test. Ties for greatest height satisfy the requirement at each highest corner.

Three earlier certificates apply directly to the three remaining possibilities in the table. Let \(z\) be the physical perpendicular foot from the actual uniform volume centroid to its resting plane, with the centroid at the origin. Each certificate tests a chosen physical corner \(v\) using \(z\cdot(x_i-x_v)\ge0\) for every corner and \(-z\cdot x_v\ge(207/100)|z|^2\). The first statement is precisely the top-height comparison. With the seven-plus-one face tree the opposite standing ratio exceeds \(7/3>207/100\), so the second test holds on each candidate. These comparisons are unchanged by multiplying all physical coordinates by the same positive scale. The edge tree, orientation from the unstable root, and cyclic resting rim match the source certificate exactly. In their archive the records are named `new/f01245-v3-d7.json.gz`, `new/f01245-v6-d7.json.gz` and `new/f02345-v6-d7.json.gz`. [Published opposite-height certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-opposite-height-transfer.zip)

Across the 6,999 assignments with this tree pair, the seven-step theorem leaves 26,222 possible highest-corner sites. These three physical certificates eliminate 87 of the sites in 61 assignments. Exactly the two listed assignments lose every possible highest corner. Applying this result alone leaves 61,588 of 61,590 assignments on the same 514 layouts. The expression `excluded.json.gz` stores only the two excluded marks, so other results can be combined by exact set union.

Extract the archive and run `python -B -S replay.py`. It rebuilds the two rooted trees and the true cyclic wall orders, checks all triangulations by ear removal, and replays the three physical certificates with 72 integer positive definite matrices in both pivot orders. The optional argument `--archives DIRECTORY` also authenticates the two parent archives by SHA-256 and checks the relevant bytes against the original public releases. No new matrix search is required.

The replay archive is 364,945 bytes. Its SHA-256 is `efb92ef4936212338de733fcb44cb51b1f736d0d57c027c655d71c5cd5bbfdfe`. [Download the two-assignment proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seven-arm-highest-two-assignments.zip)
