# A volume test for three supporting walls at a corner

Research directed by Taylor Bereiter, with proof development, computation and verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

At a corner of a homogeneous convex polyhedron where three edges meet, label the three neighboring corners and the three incident walls in opposite pairs. Write each wall as \(q_j\cdot x\le1\), with the true center of mass at the origin. Let \(s_j=1-q_j\cdot a_j\) be the slack of the opposite neighbor. Let \(\mu\) be the fraction of the body's volume cut off by the plane of the three neighbors. Then

\[
s_1s_2s_3\le64\mu,\qquad s_1+s_2+s_3\le8+4\mu .
\]

A tetrahedron attains equality in both. The product inequality is strict for a polyhedron with more than four corners. The earlier three-quarter theorem consequently gives a slack sum below 11 at every simple corner of a prize body. The packing result below gives a smaller threshold at one of the corners. [Three-quarter theorem](simple-corner-three-quarters.md)

## Proof by integrating an affine function

In dimension \(d\), take independent supporting covectors \(q_i\) with \(q_i\cdot x\le1\) on a convex body \(P\) of positive volume and centroid zero. Let \(Q\) be the matrix with these rows. The affine map \(y=\mathbf1-Qx\) sends \(P\) to a set \(A\) in the nonnegative orthant whose centroid is \(\mathbf1\). The mean of \(d+1-\sum_i y_i\) on \(A\) is one. Therefore

\[
|P|\,|\det Q|=|A|
=\int_A(d+1-\textstyle\sum_i y_i)\,dy
\le\int_{y_i\ge0}(d+1-\textstyle\sum_i y_i)_+\,dy
=\frac{(d+1)^d}{d!}.
\]

The last integral is the volume of the positive simplex of intercept \(d+1\) multiplied by the mean value one of the affine integrand there. Equality forces \(A\) to equal that simplex up to a null set, and convex bodies with interior then agree as closed sets. The proof uses elementary integration and makes no priority claim for this general extremal inequality.

In dimension three let \(h\) be the corner and let \(E\) have columns \(a_j-h\). Then \(QE=-\operatorname{diag}(s_1,s_2,s_3)\) and \(|\det E|=6\mu |P|\). Taking determinants gives the first inequality. Each slack is at most four: the affine slack is nonnegative, has mean one, and the body can be triangulated from a vertex attaining its maximum. Each such tetrahedron has mean slack at least one quarter of that maximum. For \(0\le b_j=s_j/4\le1\), the elementary inequality \(\prod b_j\ge1-\sum (1-b_j)\) gives the slack sum bound.

## Packing several corner tetrahedra

Two nonadjacent simple corners have corner tetrahedra with disjoint interiors. Each vertex of one's tetrahedron lies in the closed halfspace beyond the other's cutting plane. Thus the corners whose tetrahedra cover any point away from their boundaries form a clique in the graph of simple corners. Choose nonnegative weights \(w_h\) with weight sum at most one on each clique. Integration gives \(\sum_h w_h\mu_h\le1\). If \(k=\sum_h w_h\), some positively weighted corner has \(\mu_h\le1/k\). At that corner the slack product is at most \(64/k\) and the slack sum at most \(8+4/k\). Both bounds there are strict for a polyhedron with more than four corners, by strictness of the product.

For the 534 layouts in the referenced 17-edge census, the optimal clique-constrained weights give the following guarantees. The proof archive includes rational primal and dual optima on all 633 original layouts. The dual covers every simple vertex with total clique weight at least one. Equality of the primal and dual values verifies optimality for this packing problem.

| Optimal weight \(k\) | Layouts at the 534 cutoff | Slack sum at some simple corner |
|---:|---:|---:|
| 3 | 118 | below 28/3 |
| 7/2 | 9 | below 64/7 |
| 4 | 397 | below 9 |
| 5 | 10 | below 44/5 |

These thresholds constrain the coordinates of every candidate on the specified layouts. The packing calculation alone eliminates no layout. [534-layout input census](534-layout-census.md) · [Exact proofs and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-corner-sweeps-and-slacks.zip)
