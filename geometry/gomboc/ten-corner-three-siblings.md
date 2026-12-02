# Six uphill steps when three branches meet in a ten-corner solid

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Consider a convex three-dimensional polyhedron with ten corners, uniform volume density and exactly one strictly unstable corner. Choose an uphill parent for every other corner, directing the resulting tree toward the unstable corner. If any vertex has at least three children, **some path to the root contains at least six steps**, passing through seven distinct corners. This applies to true-edge choices and to comparisons joining nonadjacent corners. In centroid-centered coordinates the comparison is $x_i\cdot(x_j-x_i)\ge0$ for a step $i\to j$.

The result also classifies the shortest remaining trees. If the longest path to the root has exactly five steps, the undirected tree must be one of the following:

* A path with the root five steps from one end and four from the other.
* A tree with a single branching vertex. From it two leaves are one step away. In the third direction the root is four steps away, followed by a three-step arm on the other side of the root.

These are necessary conditions. Whether either tree is realizable remains open. This result excludes the 675th of the 719 rooted shapes on ten vertices. The counts left at heights five through nine are **2, 17, 16, 8 and 1**. It applies at every edge count, for every number of stable faces. The seventeen-edge complementary-tree argument already excluded the newly treated shape there, so the count of remaining whole seventeen-edge layouts is unchanged. [Earlier unrestricted classification](ten-corner-depth-five.md) · [Earlier seventeen-edge result](six-corner-steps-or-hamiltonian.md) · [Standalone archive and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-corner-three-siblings.zip)

## Why the three-sibling tree fails

The earlier unrestricted classification left one additional height-five tree. Label its root 0. Its long arm follows $0,1,2,3,4$, with children $5,6,7$ of vertex 4. Its other arm follows $0,8,9$. Suppose the nine indicated uphill comparisons hold. There are two steps to the contradiction.

**The leaves would have to form a large face.** Triangulate each boundary polygon using its own corners, then cone the faces missing 0 to that vertex. If $w_i$ is the total volume fraction of tetrahedra whose three base corners include $i$, the uniform centroid identity is $x_0+\sum_i w_i x_i=0$. Write $m=9/25$. Suppose the tetrahedron based on $567$ receives fraction at most $m$, with fraction zero if it is absent. The extreme allowed distributions place all mass on one of the 83 other base triples, or place $m$ on $567$ and $1-m$ on one other triple.

One fixed vector $y=\sum_i q_i x_i$ has strictly positive inner product with $x_0+\sum_i w_i x_i$ at every one of those 166 distributions. For each distribution the integer certificate subtracts nonnegative multiples of the nine uphill inequalities from twice this inner product, after scaling by its denominator. The resulting quadratic form is positive definite. Taking convex combinations contradicts the centroid identity. Hence **every fan assigns strictly more than $9/25$ of the total volume to $T=[0,5,6,7]$**. The triangle $567$ must be a genuine face, since any polygon containing it and a fourth corner could be triangulated from that fourth corner to avoid it. [General root-fan proof method](forced-faces-of-three-uphill-trees.md)

**That tetrahedron leaves too little freedom for the other corners.** Write $E=1/m-1=16/9$. For $i\in I=(0,5,6,7)$ let $\lambda_i$ be the barycentric coordinate relative to $T$, and set $b_i=-\min_P\lambda_i$. The true supporting face gives $b_0=0$. The exterior pyramids from the four faces of $T$ to points attaining the corresponding minima have disjoint interiors. Indeed, in the interior of the $i$th pyramid the ratio $-\lambda_i/b_i$ is strictly largest among those with positive $b_i$. The pyramids have volumes $b_i V(T)$, so $\sum_i b_i\le E$. Add slack to the three nonroot bounds and write them as $E\beta_i$ with $\beta_i\ge0$, $\sum_i\beta_i=1$ and $\beta_0=0$. [Disjoint-pyramid bound](stable-faces-and-inscribed-tetrahedra.md)

In particular, all six other corners are in the *same* translated dilation of $T$. For each such $v$ there are probability weights $\gamma_{vi}$ on $I$ such that

$$
9x_v=25\sum_{i\in I}\gamma_{vi}x_i-16\sum_{i\in I}\beta_i x_i.
$$

Take $\gamma_{vi}=(\lambda_i(x_v)+E\beta_i)/(1+E)$. The translation weights $\beta_i$ also constrain the true centroid $g=0$. Put $A_i=\lambda_i(g)$. The nonnegative affine function $\lambda_i+E\beta_i$ reaches at least $1+E\beta_i$ at corner $i$. Its volume mean is at least one quarter of its maximum in dimension three, by taking homothetic copies about a maximizing point. Thus $4A_i\ge1-3E\beta_i$. The inscribed-simplex centroid bound gives $4A_i\le1+E$. Equivalently, there are probability weights $\alpha_i$ on $I$ with

$$
4A_i=1+3E\alpha_i-3E\beta_i,\qquad 1-3\alpha_i+3\beta_i\ge0.
$$

The coordinates $A_i$ themselves may be negative. Their defining identity is $\sum_i A_ix_i=0$. Separately, setting aside exactly $m$ of the volume from $T$ in a fan from 0 gives residual participation probabilities $0\le a_i\le1$ with $\sum_{i=1}^9 a_i=3$. The original centroid equation becomes

$$
25x_0+9(x_5+x_6+x_7)+16\sum_{i=1}^9 a_i x_i=0.
$$

The exact contradiction combines these vector identities with the uphill comparisons. [Inscribed-simplex centroid bounds](ten-percent-centroid.md)

## Exact verification

Normalize $|x_0|=1$. Form the Gram matrix of the ten corner vectors and its products with the nonnegative scalar weights. The 54 positive semidefinite matrices represent the original Gram matrix, 18 residual participation weights and complements, three $\beta_i$, four $\alpha_i$, four slacks $1-3\alpha_i+3\beta_i$ and 24 weights $\gamma_{vi}$. Each matrix inherits the uphill and root-radius inequalities. It also inherits the angular bound $x_i\cdot x_j\ge-\cos^{d+1}(\pi/(d+1))|x_a|^2$ at the lowest common ancestor $a$ of $i,j$, where $d$ is their tree distance. The independent checker recomputes rational outward bounds for these constants. [Ancestor angular bound and proof](ten-corner-depth-five.md)

Starting with $-10^{10}|x_0|^2$, the certificate adds integer multiples of the 1,290 equations and subtracts nonnegative multiples of the 3,402 inequalities. The result must be negative. When the checker collects its coefficients by Gram block, all 54 doubled symmetric coefficient matrices are strictly positive definite under exact integer elimination. Their scalar products with the physical positive semidefinite matrices sum to a nonnegative value, giving the contradiction.

Extract the archive and run **python -B -S replay.py** to verify the new 166 face-and-volume tests and the 54 final matrices. Use **python -B -S replay.py --full** to replay the complete earlier classification as well. Both checks use standard Python and integer arithmetic. [Download the proof and its prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-corner-three-siblings.zip)
