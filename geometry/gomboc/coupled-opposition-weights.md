# A matrix identity for the centroid weights

Research directed by Taylor Bereiter with OpenAI Codex. December 1, 2026. External mathematical review is pending.

The centroid gives a relation between each corner and all the others. Using the actual volumes ties the relations together. The same identity holds for the corners of a homogeneous polyhedron and, with different weights, for the corners of its polar. We give the derivation because it supplies additional constraints in searches for polyhedra with very few faces. The identity applies without assumptions on the equilibria.

Write the position vectors as rows of a matrix X with three columns, measured from the volume centroid of the original solid. In both constructions below there are a nonnegative matrix W and a column vector s such that

$$
W\mathbf 1=3\mathbf 1,\qquad WX=-X,\qquad W_{ii}=0,\qquad W^2+W=4\mathbf 1s^{\mathsf T}.
$$

In particular, for each fixed column j the quantity $W_{ij}+\sum_k W_{ik}W_{kj}$ has the same value for every choice of i. Also $\sum_{i<j}W_{ij}W_{ji}=6$. This last equality follows by taking the trace and using $\sum_j s_j=3$.

## The original polyhedron

Fix any triangulation of its boundary using the original corners. For a boundary triangle T and a point q in the solid, let $p_T(q)$ be the volume of the tetrahedron with base T and apex q, divided by the volume of the entire solid. This is an affine function of q throughout the solid, including on its boundary. These tetrahedra partition its volume, so their weights sum to one.

Set $W_{ij}=\sum_{T\ni j}p_T(x_i)$ and $s_j=\sum_{T\ni j}p_T(0)$. Every entry of W is between zero and one. Its diagonal vanishes because every triangle containing i lies in a plane through $x_i$. The row sum is three because every triangle has three vertices. Taking the volume-weighted sum of the tetrahedron centroids gives $x_i+\sum_j W_{ij}x_j=0$. Taking the apex at zero gives $s^{\mathsf T}X=0$, and $s^{\mathsf T}\mathbf1=3$.

Since the weights are affine in the apex, write $W=\mathbf1s^{\mathsf T}+XL$. The equalities above and the full column rank of X give $L\mathbf1=0$ and $LX=-I_3$. Multiplication gives the claimed quadratic identity. There is a further restriction for any set J of vertices with no pair joined by an edge of the triangulation. Each triangle contains at most one member of J, hence $\sum_{j\in J}W_{ij}\le1$ for every i.

## The polar

Write the original solid as $x_j\cdot p\le1$ and now use the polar vertices $x_j$ as the rows of X. Let $A_j,H_j,c_j$ be the area, distance to the origin and area centroid of facet j of the original body. Put $s_j=A_jH_j/V$, where V is the volume. The facet pyramids give $\sum_j s_j=3$ and $\sum_j s_jc_j=0$. By the divergence theorem, $\sum_j s_jx_j=0$ and $\sum_j s_j c_jx_j^{\mathsf T}=I_3$. Put $W_{ij}=s_j(1-x_i\cdot c_j)$. This is nonnegative and has zero diagonal. It has the same factorization as above with column j of L equal to $-s_jc_j$. The quadratic identity follows.

There is also a common centered row. The affine subspace concentration theorem of Freyer, Henk and Kipp applied to the single polar point $x_j$ gives $s_j\le3/4$. Consequently $u_j=4s_j/3$ satisfies $0\le u_j\le1$, $\sum u_j=4$ and $\sum u_jx_j=0$. Equivalently, zero belongs to the convex hull of the sums of four distinct polar vertices. For this equivalence, the vertices of the coefficient polytope $[0,1]^n\cap\{\sum u_j=4\}$ are exactly the zero-one vectors of weight four. [Freyer, Henk and Kipp, Theorem 1.1](https://arxiv.org/abs/2207.08477)

Applied in dimension three, the centroid asymmetry inclusion gives $-P/3\subseteq P$, so $W_{ij}\le4s_j=3u_j$. If facets i and j meet, the nonnegative affine function $1-x_i\cdot p$ reaches zero on facet j and has maximum at most four. Apply the two-dimensional centroid asymmetry inclusion in the plane of that facet. The value at its area centroid is at most two thirds of the maximum, which sharpens the inequality to $W_{ij}\le2u_j$. Together with the previously derived individual cap these bounds relate weights in different rows to one common set of pyramid volumes. [Individual coefficient bound and derivation](sharp-polar-coefficients.pdf)

The accompanying exact Python checker constructs both matrices on a tetrahedron and a square frustum. It also accepts integer halfspace data for other rational polyhedra and was checked on Reshetov’s 14-face example. Run `python -B -S check_opposition_matrix.py` to reproduce the two included examples. [Rational checker](check_opposition_matrix.py)

Lifting the polytope by the affine height above a face also bounds each polar weight in terms of the covariance of two face directions. [Derivation and equality cases](lifted-centroid-weights.md)
