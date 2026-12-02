# Eight uphill trees cannot lead to a four-edge peak

Research directed by Taylor Bereiter, with proof development, computation and independent exact replay by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

Consider a uniform-density convex polyhedron with seventeen edges, one strictly unstable corner, one strictly stable face and no other equilibria. Previous work shows that it must have ten corners. Suppose four edges meet at the unstable corner and only one of those edges enters it in a complementary uphill tree. **Eight of the sixteen one-child tree shapes in the unrestricted catalog are impossible here.** A ninth is impossible when the farthest corner of the corresponding polar quadrilateral lies on the edge dual to the entering edge. These statements apply to the indicated choice of tree. A layout can admit other choices. [Ten-corner necessity](seventeen-edges.pdf) · [Geometric distance theorem](four-valent-peak-distance.md) · [Complementary trees](shadow-pair.tex) · [Proof data and independent checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-four-valent-peak-trees.zip)

## A projection bound for any number of edges

Take any uniform-density convex three-polyhedron with ten corners and one strictly unstable corner. Center its vertices at the volume centroid, label the unstable root $0$, and choose a tree of comparisons $x_i\cdot(x_j-x_i)\ge0$ toward that root. The parents may also be nonadjacent corners. When the root has a single child, label it $1$. Put

$$u=\frac{x_0\cdot x_1}{|x_0|^2}.$$

The table lists a strict upper bound for every realization of each indicated rooted tree. Parent lists give the parent of labels $1$ through $9$ in order. The IDs are zero-based indices in the lexicographically sorted 46-entry survivor file of the published 673-shape classification. Both trees excluded by the later unrestricted 674th and 675th results have two children at the root. The sixteen one-child shapes are therefore the same in those three catalogs. [Original classification](primal-coupled-673.md) · [Depth-four tree](ten-corner-depth-five.md) · [Three-sibling tree](ten-corner-three-siblings.md)

| ID | Parents of vertices 1 through 9 | Upper bound on $u$ |
|---:|---|---:|
| 4 | 0,1,2,3,4,5,6,7,4 | $7937/10000$ |
| 5 | 0,1,2,3,4,5,6,7,3 | $7937/10000$ |
| 6 | 0,1,2,3,4,5,6,7,2 | $7937/10000$ |
| 10 | 0,1,2,3,4,5,6,6,5 | $7937/10000$ |
| 11 | 0,1,2,3,4,5,6,6,4 | $7937/10000$ |
| 12 | 0,1,2,3,4,5,6,6,3 | $7937/10000$ |
| 13 | 0,1,2,3,4,5,6,6,2 | $7937/10000$ |
| 16 | 0,1,2,3,4,5,6,5,8 | $7937/10000$ |
| 3 | 0,1,2,3,4,5,6,7,5 | $17/20$ |

## Why the geometry demands a larger projection

Scale $|x_0|=1$. In the polar about the same centroid the four incident edges give a quadrilateral face $x_0\cdot y=1$ whose perpendicular foot $z=x_0$ lies inside. The three edges complementary to the unique entering edge carry polar uphill steps. Their perpendiculars from $z$ cannot land strictly between their endpoints. The fourth edge must have an interior perpendicular, since a nearest boundary point to an interior point of a convex polygon lies in the relative interior of an edge. Call its distance from $z$ in the quadrilateral plane $h$. The fourth edge is also in $x_1\cdot y=1$. With $v=|x_1|^2\le u<1$ we get

$$h^2=\frac{(1-u)^2}{v-u^2}\ge\frac{1-u}{u}.$$

If the farthest corner is off this edge, the planar quadrilateral proof gives its projection onto the inward normal from $z$ at least $(8+6\sqrt3)h$. At that corner $x_1\cdot y$ is at least $-3$ because $-x_1/3$ is in the physical polyhedron. The two statements imply $u\ge(5+6\sqrt3)/(9+6\sqrt3)>7937/10000$. If the farthest corner is on the distinguished edge, the planar reach is at least $49h$. The polar outer radius is below $41/2$, so $1+(49h)^2<(41/2)^2$, giving $u>9604/11281>17/20$. Comparing these lower bounds with the table proves the seventeen-edge conclusions. The planar inequalities allow endpoint perpendiculars on the other edges. Every stated tree exclusion concerns a complementary pair satisfying the weak uphill inequalities. For existence testing one can use the complementary pair after a generic affine perturbation preserving the equilibria. [Complete geometric proof](four-valent-peak-distance.md) · [Off-edge estimate](nine-face-quadrilateral-returns.md) · [Endpoint estimate](quadrilateral-rest-edge-distance.md) · [Radius ratio](seventeen-edge-radius-20-5.md)

## How the upper bounds are certified

Let $G_{ij}=x_i\cdot x_j$. Coning a boundary triangulation to any chosen corner $h$ partitions the solid into tetrahedra of nonnegative volumes. For each $i\ne h$ take $w_{hi}$ to be the sum of the relative volumes of tetrahedra whose base triangle contains $i$. Then $0\le w_{hi}\le1$, $\sum_{i\ne h}w_{hi}=3$, and the volume centroid equation is $x_h+\sum_{i\ne h}w_{hi}x_i=0$. This also gives $-x_h/3$ as a convex combination of the other corners. Use centers $h=0,1,2$. The 55 positive semidefinite matrix variables of the relaxation represent $G$ and the two multiples $w_{hi}G,(1-w_{hi})G$ for each of the 27 weights. Summing or pairing these blocks and taking inner products of the centroid equation gives 1,680 scalar equalities.

Each block satisfies the same homogeneous comparisons as $G$. The root dominates all squared norms, and each arrow satisfies $G_{ij}\ge G_{ii}$. Replacing the parent of $i$ by $j$ gives another necessary comparison when that replacement would close a cycle or give an excluded rooted shape. In that case $G_{ij}\le G_{ii}$. Any weak ascent gives strictly increasing endpoint radii because the endpoints are distinct. The 673-shape classification applies even when a comparison joins nonadjacent corners.

For two vertices $i,j$ at tree distance $d$, write $w$ for their deepest common ancestor. The angle of a rising step of angle $\theta$ gives $|x_{\rm child}|\le|x_{\rm parent}|\cos\theta$. If $x_i\cdot x_j<0$, the angles of the $d$ steps together with the supplement of the angle between $x_i$ and $x_j$ sum to at least $\pi$. Applying concavity of $\log\cos$ gives

$$G_{ij}\ge-\cos^{d+1}\!\bigl(\pi/(d+1)\bigr)G_{ww}.$$

The checker verifies rational upper bounds for these angular factors. To contradict $u\ge a/b$ it adds $bG_{01}-aG_{00}\ge0$ to each block. All equality multipliers are unrestricted integers, and all inequality multipliers are nonnegative integers. For every recorded tree and threshold, their signed sum minus a positive multiple of $G_{00}$ has a strictly positive definite coefficient matrix in all 55 blocks. Its value on genuine blocks would therefore be nonnegative. The equalities, inequalities and $G_{00}>0$ force the same value to be strictly negative.

Extract the proof archive and run **python -B -S replay.py** with standard Python 3.10 or later and assertions enabled. It authenticates and reruns the complete 673-shape prerequisite and the radius arithmetic, reconstructs the tree diagrams and their geometric inequalities, and verifies 495 integer matrices by reverse fraction-free elimination. All nine proofs have zero diagonal padding and zero rounding charge. The option **--only-new** rechecks the nine new proofs and authenticates the prerequisite archives while skipping their earlier arithmetic. [Download proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-four-valent-peak-trees.zip)
