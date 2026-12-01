# At most ten uphill arrows among the nine face normals

Research directed by Taylor Bereiter. Proof and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review.

**Theorem.** Place the origin at the uniform volume centroid of a convex three-dimensional polyhedron with nine faces and one strictly stable face in the nondegenerate class. Write its supporting planes as $q_i\cdot x=1$. Draw an arrow $i\to j$ when $j\ne i$ and $q_i\cdot(q_j-q_i)\ge0$. Count every other face satisfying the comparison, including nonadjacent faces. There are **at most ten arrows in total**. Each of the eight nonroot faces needs an uphill choice, so at most two choices beyond those compulsory eight exist. Of the 52 remaining radius-ordered diagrams with ten arrows allowed by the earlier tree theorem, the enclosed certificates exclude 45. Seven diagrams remain open under this test. This result imposes no bound on the original number of vertices or unstable corners. It does not change the minimum-edge bounds for the prize problem.

### From tree shapes to nine diagrams

Order the nine vectors by nonincreasing length, breaking ties arbitrarily. Along an uphill arrow $i\to j$, $|q_j|^2\ge |q_i|^2+|q_j-q_i|^2>|q_i|^2$. Thus each arrow goes to a lower index, and choosing any one parent at each nonroot gives a tree. The preceding centroid theorem allows only six rooted tree shapes. Exhaustive enumeration of the $8!$ parent tuples and their compatible additional arrows yields 70 radius-ordered single-parent diagrams, 105 nine-arrow diagrams, 52 ten-arrow diagrams and nine eleven-arrow diagrams. None can have twelve arrows, since any selected twelve would itself pass all the tree conditions. [Six-tree theorem and prerequisite certificates](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/polar-coupled-280.md)

### The centroid test

Normalize $|q_0|=1$ and put $G_{ij}=q_i\cdot q_j$. This matrix is positive semidefinite. Radius order and the prescribed arrows give linear inequalities in its entries. For a missing arrow from $i$ to a lower index $j$ use the necessary weak inequality $G_{ij}\le G_{ii}$. In every tree selected from the diagram, take vertices $i,j$ whose paths meet at $w$ with a combined $d$ steps back to $w$. Then

$$G_{ij}\ge-\cos^{d+1}\!\left(\frac{\pi}{d+1}\right)G_{ww}.$$

Indeed, on a child-to-parent step of angle $a$ the child's norm is at most the parent's norm times $\cos a$. When the endpoints make an obtuse angle $\theta$, the $d$ step angles together with $\pi-\theta$ sum to at least $\pi$. Concavity of $\log\cos$ bounds the product of their cosines. The checker verifies the rational upper bounds used in place of these constants.

For any marked face $h$, a theorem about the physical volume centroid supplies coefficients satisfying

$$q_h+\sum_{i\ne h}w_{hi}q_i=0,\qquad \sum_{i\ne h}w_{hi}=3,\qquad 0\le w_{hi}\le 5549/5000.$$

In some certificates we also use the physical pyramid weights $u_i\in[0,1]$, with $\sum u_i=4$ and $\sum u_i q_i=0$. All rows must hold for the same nine vectors. [Individual polar coefficient bound](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/sharp-polar-coefficients.pdf) · [Pyramid weights](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/coupled-opposition-weights.md)

Set $p_{hi}=5000w_{hi}/5549$. Alongside $G$, introduce $p_{hi}G$ and $(1-p_{hi})G$ for each selected coefficient, and analogous blocks for any selected $u_i$. Both blocks are positive semidefinite and satisfy every homogeneous diagram inequality. Their sum is $G$. Multiply the weight-sum identities by $G$ and take dot products of the vector identities against each $q_j$. These are exact linear equations in the lifted matrix entries. In a feasible realization all the blocks would satisfy these equations simultaneously.

The enclosed integer multipliers contradict $G_{00}=1$. The checker reconstructs the residual in each matrix block, verifies positive definiteness after the supplied integer padding, and charges the padding and every odd off-diagonal rounding error against a common budget. Each scalar weight and its complement sum to one, and each original matrix entry has absolute value at most one. The computed total error is strictly below the normalized contradiction. The standalone checker uses fraction-free elimination in reverse order, independently of the numerical discovery code.

Run `python -B -S proof_check.py` in the extracted directory with assertions enabled. The replay requires only Python's standard library. The seven ten-arrow possibilities are listed in `remaining-ten.json` as full parent sets in radius order. Their survival certifies no actual polyhedron. [Exact census, coefficients and standalone replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-weighted-arrow-census.zip)

A subsequent certificate uses the position of the stable face's contact point to exclude one more diagram, leaving six of the original 52 ten-arrow possibilities. [Stable-face weight inequalities and exact replay](stable-foot-weight-census.md)
