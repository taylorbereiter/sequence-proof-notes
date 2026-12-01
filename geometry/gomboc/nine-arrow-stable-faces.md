# A triangular resting face forces a distant triangular loop at seventeen edges

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review.

Suppose a uniform-density convex polyhedron has seventeen edges, nine physical faces and exactly one stable face and one unstable vertex, with nondegenerate equilibria. Write its supporting planes as $q_i\cdot x=1$ about its volume centroid. Draw an arrow from $i$ to $j$ whenever $i\ne j$ and $q_i\cdot(q_j-q_i)\ge0$. Count comparisons between all faces, including those without a shared edge.

**Theorem.** If the resting face is triangular and there are nine arrows, the only loop, after forgetting the arrows' directions, is a triangle. Its nearest face is at least five arrow steps from the resting face, allowing steps in either direction. There are just two remaining directed graphs. Each consists of a chain going toward the stable face and one shortcut across two steps at its far end. In one graph the chain passes through all nine faces. In the other it passes through eight, and the remaining face points directly to the stable face.

The earlier short-cycle theorem left five directed graph classes at nine arrows, with twenty-nine possible orders of face radii. This proof rules out a triangular resting face in classes 5, 6 and 7, including every order of their radii. Classes 13 and 104 survive the new test. Their chains have respectively seven and eight steps, and the distances to their loops are five and six. These numbers describe necessary conditions. Existence in either class remains open. [Earlier short-cycle theorem](nine-face-short-cycles.md)

### Geometric proof

Set the physical inradius about the centroid to one. Then the unit polar vertex $q_0$ is the stable face's resting point. The outer radius $K$ is less than $41/2$ for a seventeen-edge body. We may therefore use $M=41/2$ as a common length bound for the physical triangle's corners. Write them $Mz_1,Mz_2,Mz_3$ with $|z_i|\le1$. Writing $c$ for the triangle's area centroid gives $M(z_1+z_2+z_3)=3c$. The resting point belongs to the triangle, every corner lies on its supporting walls, and all other polar vertices give supporting inequalities there. The previous triangular-face proof gives the corresponding Gram equations, the physical volume-weight identities, and the inequalities imposed by each known contact. [Triangle geometry and volume weights](ten-arrow-triangular-rest.md) · [Radius bound](seventeen-edge-radius-20-5.md)

In all three classes, two faces have the stable face as their sole uphill target. An incident polar edge must lead uphill, since the incident edges generate the tangent cone. Thus those two specified walls share edges with the resting face. In classes 5 and 7 the other wall can be left unnamed. In class 6 there are six possible labels for that third wall, and we check them all. Every marked triangle wall contains two of its three corners. Two marked walls meet at their common triangle corner, even when other faces also meet there. The checker constructs these contact conditions from the diagram and the chosen wall labels.

For two of the class-6 cases we also use the three neighbors $a,b,c$ of the three-valent root $q_0$ in the polar polyhedron. The three edge directions form a basis of its tangent cone. Every other polar vertex $q_h$ lies in that cone and outside the tetrahedron with corners $q_0,a,b,c$, since it is extreme. Consequently $[q_0,q_h]$ meets the triangle with corners $a,b,c$. There are weights $0\le t\le1$, $\lambda_j\ge0$, $\sum\lambda_j=1$ such that

$$t q_h+(1-t)q_0=\lambda_1 a+\lambda_2 b+\lambda_3 c.$$

For the common Gram matrix $G$ the matrices $tG,(1-t)G$ add to $G$, as do the three $\lambda_jG$. They are positive semidefinite. Taking the displayed vector equality against each modeled vector gives linear constraints on these matrices. The last case also imposes the common homogeneous Gram inequalities on each of these nonnegative multiples. These two certificates contain 272 matrix blocks apiece. The other six contain 247 apiece.

All eight triangle certificates use the specified arrows, the reversed weak inequalities for absent arrows, and the fact that the stable face maximizes $|q_i|$. Incomparable nonroot radii can occur in either order. The geometric exclusions hold already for a nine-face uniform body with one stable face and centered radius ratio at most $41/2$. The seventeen-edge mono-monostatic hypotheses supply that bound.

The packet also proves a separate fact without an upper bound on the body's radius or any assumption that the stable face is triangular. In directed classes 5 and 7 the resting point $b$ and the stable face's area centroid $c$ satisfy $|c-b|>\sqrt{21}/15$ in units of the inradius. Indeed $(3c-b)/2$ belongs to that face by planar centroid asymmetry. The two exact certificates exclude length at most $11/10$ for this point, using only that bound in the stable-face centroid equations. Since $b$ is perpendicular to $c-b$ and $|b|=1$, its squared length is $1+(9/4)|c-b|^2$. [Face-centroid equations](ten-arrow-stable-face-extent.md)

### Count on the seventeen-edge face maps

The twenty-nine surviving radius orders are counted separately on each of the 633 ten-vertex polyhedral maps, taking the nine faces as physical faces. The count begins after the linear-functional and complementary spanning-tree tests in the previous census. Each pair of map and labeled face order is counted once per diagram whenever it admits at least one compatible tree. An assignment with a different ordering of its faces can therefore count separately. Additional whole-map exclusions developed elsewhere are not applied to this baseline. [Complementary spanning trees](shadow-pair.pdf) · [Source census](nine-face-short-cycles.md)

| Directed class | Surviving radius orders | Compatible assignments | Assignments with triangular rest | Excluded here |
|---|---:|---:|---:|---:|
| 5 | 4 | 535,712 | 246,320 | 246,320 |
| 6 | 12 | 4,410,516 | 1,859,256 | 1,859,256 |
| 7 | 4 | 1,651,648 | 688,560 | 688,560 |
| 13 | 8 | 3,402,984 | 1,444,208 | 0 |
| 104 | 1 | 425,373 | 247,822 | 0 |
| **Total** | **29** | **10,426,233** | **4,486,166** | **2,794,136** |

The result excludes 62.28% of the triangular assignments, or 26.80% of all assignments in this nine-arrow census. The two surviving classes account for 1,692,030 triangular assignments. The minimum edge count remains open.

Run `python -B -S verify.py` in the extracted directory to check all integer proofs, graph relabelings, and the tallies from 633 map receipts. To regenerate those receipts from the face maps, run `node nine_layouts.cjs 0 633` and then `python -B -S tally.py --frozen`. [Exact certificates, face maps and reproducible census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-arrow-stable-faces.zip)
