# One unstable corner in a ten-corner solid forces five uphill steps to that corner

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Theorem.** In a uniform, full-dimensional convex polyhedron with ten vertices and exactly one strictly unstable corner, every tree of uphill steps to that corner contains a directed path of at least five steps. In particular, one can follow five actual edges through six different corners towards the unstable one, with the distance from the center of mass increasing along the path. The theorem holds for any number of edges and stable faces. It also holds for trees permitting jumps to nonadjacent corners if they satisfy the same radial inequalities.

In coordinates centered at the physical volume centroid, a step $x_i\to x_j$ is uphill when $x_i\cdot(x_j-x_i)\ge0$. This weak initial derivative suffices for strict increase in radius between distinct endpoints, since $|x_j|^2-|x_i|^2=2x_i\cdot(x_j-x_i)+|x_j-x_i|^2$. At each vertex other than the unique strictly unstable corner, at least one incident edge has a nonnegative initial derivative. These choices give a rooted tree, as distances increase and there are finitely many vertices.

There are 719 rooted shapes up to relabeling. An earlier unrestricted calculation excluded 673. Its only remaining shape of height at most four has the parents below. The present argument excludes it, bringing the total to **674 of 719**. The 45 surviving shapes have heights five, six, seven, eight and nine in counts 3, 17, 16, 8 and 1. A previous proof excluded the height-four shape specifically in complementary pairs at seventeen edges. [Unrestricted 673-shape proof](primal-coupled-673.md) · [Earlier seventeen-edge theorem](five-corner-shadow-steps.md) · [New exact proof and both prerequisites](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-corner-depth-five.zip)

## The tetrahedron forced by a shallow tree

Number the root 0. One arm follows $0,1,2,3$, with children 4 and 5 of 3; the other arm is $0,6,7,8,9$. In any realization, a preceding joint-projection proof forces $459$ to be a true physical triangular face. The tetrahedron $T=[0,4,5,9]$ would hold more than $81/100$ of the volume. The same prerequisite proves $x_0\cdot(x_0+\sum_{i\in A}x_i)>0$ for each of the 83 other triples $A$ among the nine nonroot vertices. A fan from 0 has volume-weighted mean of these four-vertex sums equal to zero. Thus the sum for $459$ has nonpositive root projection and the three corresponding corner projections are the three least among nonroot vertices. Otherwise replacing one by a strictly smaller projection gives a second triple with nonpositive sum. [True-face, mass and projection certificates](forced-faces-of-three-uphill-trees.md)

Write $m=81/100$ and $E=1/m-1=19/81$. Give $T$ its four barycentric coordinates $\lambda_i$ for $i\in I=(0,4,5,9)$, and write $\alpha_i=\lambda_i(g)$ for the true volume centroid. The sharp inscribed-simplex inequality implies

$$
\frac{31}{162}\le\alpha_i\le\frac{25}{81},\qquad
\sum_{i\in I}\alpha_i x_i=0.
$$

For $\alpha_0$ we can use the stronger lower bound $1/4$. Its zero plane is the genuine face $459$, so $\lambda_0$ is nonnegative on the whole polyhedron and attains a maximum at least one. A homothetic copy about a maximizing point shows that the volume mean of a nonnegative affine function in dimension three is at least one quarter of its maximum. [Sharp inscribed-simplex centroid inequality](ten-percent-centroid.md)

For each $i\in I$, let $b_i=-\min_P\lambda_i$. Then $b_0=0$ and $\sum b_i\le E$. Indeed, for each positive $b_i$ take a point attaining it, and cone to it from the opposite face of $T$. The cones outside $T$ have relative volumes $b_i$ and disjoint interiors. An interior point of cone $i$ has $-\lambda_i/b_i$ strictly greater than $-\lambda_j/b_j$ for any other positive $b_j$, as seen by linear interpolation from the interior of the base. Increase some of the three nonroot extents as needed to make their sum exactly $E$, and write the resulting extents as $E\beta_i$ with $\sum_{i=4,5,9}\beta_i=1$. The lower-bound argument applied to $\lambda_i+b_i$ also gives

$$
\alpha_i+\tfrac34 E\beta_i\ge\tfrac14 \qquad(i=4,5,9).
$$

Every remaining corner $v\in\{1,2,3,6,7,8\}$ belongs to the **same translated dilation** of $T$. In detail there are nonnegative $\gamma_{vi}$ summing to one for each $v$ such that

$$
81x_v=100\sum_{i\in I}\gamma_{vi}x_i-19\sum_{i=4,5,9}\beta_i x_i .
$$

Set $\beta_0=0$ and take $\gamma_{vi}=(\lambda_i(x_v)+E\beta_i)/(1+E)$. The translation term is common to all six vertices. This is stronger than enclosing each vertex in a separately translated tetrahedron. [Disjoint-cone volume budget](stable-faces-and-inscribed-tetrahedra.md)

## Combining the ascent, volume and centroid conditions

Let $G_{ij}=x_i\cdot x_j$ and normalize $G_{00}=1$. A fan from 0 contains the tetrahedron $T$. Set aside exactly $m$ of the whole volume from that sector. The remainder, normalized to mass one, has participation weights $0\le a_i\le1$ for $i=1,\dots,9$, summing to three. Each weight is the probability that a sampled remaining sector has $i$ among its three base vertices. The full centroid equation becomes

$$
100x_0+81(x_4+x_5+x_9)+19\sum_{i=1}^9a_ix_i=0.
$$

The proof uses $G$ and its multiples by nonnegative physical scalars. There are eighteen matrices for $a_i$ and $1-a_i$, four for the $\alpha_i$, three for the shared $\beta_i$, eleven for the nonnegative differences in the $\alpha$ bounds, and 24 for the six four-element lists of $\gamma_{vi}$. Along with $G$ this gives **61 positive semidefinite matrices**. Sums of weights give matrix equalities. Dotting the centroid and the six corner identities with each $x_j$ gives the remaining equalities.

Each matrix inherits the nine shadow inequalities, the root's maximal squared radius, the projection ordering and the ancestor angular bounds. For two tree vertices $i,j$ with lowest common ancestor $a$ and tree distance $d$, the latter bound is

$$
x_i\cdot x_j\ge-\cos^{d+1}\!\left(\frac{\pi}{d+1}\right)|x_a|^2 .
$$

Multiply the contraction factors on the two paths to $a$. When the endpoint product is negative, append the angle complementary to their separation angle. Their total is at least $\pi$ by the spherical triangle inequality. Concavity of $\log\cos$ gives the displayed bound. The checker validates rational outward bounds at all needed distances.

The certificate forms an integer combination of the 1,675 equations and 5,185 inequalities, using nonnegative coefficients on inequalities. Beginning with $-10^{10}G_{00}$, it adds zero from the equalities and subtracts nonnegative quantities. The resulting expression must be negative. Collect its coefficients into symmetric matrices, doubling diagonal coefficients and placing each off-diagonal coefficient unchanged in both symmetric entries. All 61 coefficient matrices are **positive definite** by exact fraction-free elimination. Thus twice that same expression is a sum of nonnegative matrix inner products. This is the contradiction. There is no numerical tolerance and no rank or surface assumption in the certificate.

Extract the archive and run **python -B -S replay.py --full** with modern Python 3. This replays the two prerequisite archives, checks the new 61-matrix certificate and regenerates the height distribution of the 45 remaining shapes. The shorter **python -B -S replay.py** checks the new certificate and uses the frozen 46-shape input. [Download the standalone proof package](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-corner-depth-five.zip)
