# An opposite corner rules out a ninth tree at a four-edge peak

Research directed by Taylor Bereiter, with proof development, computation and independent exact replay by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

A candidate seventeen-edge uniformly dense convex polyhedron has ten corners, one strictly stable face, one strictly unstable corner, and no other equilibria. Suppose four edges meet at its unstable corner and just one of them enters it in a complementary uphill tree. **At least nine of the sixteen one-child shapes in the unrestricted tree catalog are impossible in this setting.** The ninth had previously been excluded for one placement of the farthest corner in the corresponding polar quadrilateral. The argument here covers every placement. [Previous eight-tree proof](four-valent-peak-trees.md) · [Geometric lower bound](four-valent-peak-distance.md) · [Proof archive and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-four-valent-peak-opposite-corner.zip)

One consequence can be stated in terms of a single path. Suppose nine corners form a path of eight uphill edges ending at the peak, and the tenth attaches as a leaf. Number the path corners from 0 at the peak to 8 at its far end. The extra leaf cannot attach at corner **2, 3, 4 or 5**. These four cases have IDs 6, 5, 4 and 3, respectively, in the sorted catalog of 46. A given combinatorial layout can admit several other trees.

## Locating the opposite corner

Write $x_i$ for the physical corner vectors relative to the uniform volume centroid. Let $x_0$ be the unstable peak and $x_1$ its only tree child. The new assertion applies to the rooted tree with parent list $(0,1,2,3,4,5,6,7,5)$ for vertices 1 through 9. Its ID is 3. At **any edge count**, in any homogeneous ten-corner solid with this uphill tree,

$$10\,000\, x_0\cdot x_1 < 7\,937\, |x_0|^2.$$

The proof also permits an uphill comparison between nonadjacent corners. The seventeen-edge geometric theorem requires the reverse strict inequality for a physical complementary tree at the indicated four-edge peak. This gives the exclusion.

For a fixed direction $d$, choose a corner $v$ minimizing $d\cdot x_v$. Then $d\cdot x_v\le d\cdot x_j$ for every $j$. Also $-x_j/3$ lies in the polyhedron. To see this, cone boundary triangles from $x_j$. The uniform centroid is the tetrahedron-volume-weighted mean of the tetrahedron centroids, so $-x_j/3$ is a convex combination of the other corners. It follows that

$$3\,d\cdot x_v+d\cdot x_j\le0\qquad (0\le j\le9).$$

Choose $d=x_0$. In particular $x_0\cdot x_v\le-|x_0|^2/3$. Cauchy's inequality gives $9|x_v|^2\ge |x_0|^2$. These relations are linear in the entries of the common Gram matrix $G_{ij}=x_i\cdot x_j$. They hold for every minimizing corner, including tied minima.

## Exact verification

For each possible label $v$, add these inequalities to the 55-block Gram system for the tree, testing the assumption $10\,000G_{01}\ge7\,937G_{00}$. The system includes the centroid equations from three corners, tree comparisons, rational angular bounds, and comparisons forced by the authenticated unrestricted tree catalog. Each extra inequality also holds when multiplied by one of the nonnegative centroid weights of a block. Ten certificates cover all possible minimizing labels. Every branch has 55 strictly positive definite integer matrices and zero rounding charge. [Underlying Gram system and verification identity](four-valent-peak-trees.md)

Extract the archive and run **python -B -S replay.py** with standard Python 3.10 or later and assertions enabled. The checker authenticates and reruns the earlier eight-tree proof, which includes the 673-tree prerequisite and both radius estimates. It reconstructs all ten opposite-corner systems and checks 550 positive definite matrices independently of the search solver, using 16,800 equality and 75,900 inequality multipliers. Use **--only-new** to authenticate the prerequisite archive and replay only the ten new branch certificates. [Download the certificate archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-four-valent-peak-opposite-corner.zip)
