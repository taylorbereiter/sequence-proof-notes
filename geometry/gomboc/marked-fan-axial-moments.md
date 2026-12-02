# How much volume can one boundary tetrahedron carry?

Research directed by Taylor Bereiter. Mathematical development and exact computations with OpenAI Codex. December 2026. Research note awaiting external review.

Let a uniform convex three-dimensional polyhedron have a supporting plane at height zero. Choose an apex \(a\) at height one, and triangulate the polyhedron by joining \(a\) to triangles on its boundary. Use an affine height \(L\), so all vertex heights are nonnegative. Write \(\mu=\mathbb E L\), \(\nu=\mathbb E L^2\), and \(m\) for the volume fraction of a particular tetrahedron whose base triangle lies in the supporting plane. Then

$$
(1-m)(20\nu-8\mu)\ \ge\ \tfrac43(4\mu-1)^2 .
$$

When \(20\nu-8\mu>0\), this gives an upper bound on the marked tetrahedron using the observed mean and axial variance,

$$
m\ \le\ 1-\frac{4(4\mu-1)^2}
 {3(20\operatorname{Var}(L)+20\mu^2-8\mu)} .
$$

Every tetrahedron of the fan has one vertex at height one, so \(\mu\ge1/4\). Knowledge of \(m\) alone cannot raise that floor. A pyramid attains it if a triangle in a triangulation of its base occupies fraction \(m\) of the base area. Even if the marked triangle must be the entire supporting facet, the infimum is \(1/4\) at every \(0<m<1\). To see this, use parallel, concentric homothetic triangles at heights \(0,\varepsilon\), with linear scales \(1,s\), and an apex at height one over their center. For each sufficiently small \(\varepsilon>0\), increase \(s\) from one until the required volume is reached. As \(\varepsilon\) decreases to zero, \(s\) tends to \(1/\sqrt m\) and the bodies converge to a pyramid. For a true triangular base and \(m<1\), each individual body has \(\mu>1/4\). [Earlier inscribed-simplex centroid bounds](ten-percent-centroid.md)

## Proof and the contribution from each face

Write \(w_j\) for a fan tetrahedron's volume fraction, \(S_j\) for the sum of the heights of its three base corners and \(Q_j\) for the sum of their squares. The barycentric coordinates of a uniform point in a tetrahedron have first moments \(1/4\), diagonal second moments \(1/10\) and off-diagonal second moments \(1/20\). These follow by integrating monomials on the standard simplex. Summing over the tetrahedra gives two exact identities,

$$
B=4\mu-1=\sum_j w_jS_j,\qquad
A=20\nu-8\mu=\sum_j w_j(S_j^2+Q_j).
$$

Let \(k_j\) count the positive heights among the three base corners and put \(D=\sum_j w_j k_j/(k_j+1)\). Cauchy–Schwarz first gives \(Q_j\ge S_j^2/k_j\) when \(k_j>0\). Applying it across the tetrahedra gives

$$
B^2\le DA,\qquad D\le \tfrac34(1-m).
$$

One may replace \(m\) by the total volume fraction of **all** cells whose bases lie in the supporting plane. Cells of zero volume are omitted. If \(D=0\), then \(A=B=0\). For \(D>0\), equality in \(B^2\le DA\) holds exactly when one constant \(c\) describes every positive base height in cell \(j\) as \(c/(k_j+1)\). For equality in the coarser bound with \(A>0\), every cell except the marked one would also need \(k_j=3\). A marked cell with a true triangular base and \(m<1\) has an interior triangular side shared with another fan cell. Two of that neighboring cell's base corners lie in the supporting plane, so the coarser bound is strict in this case.

An explicit positive equality case for the refined bound uses the coordinate tetrahedron with apex \((0,0,1)\), base \((0,0,0),(1,0,0),(0,1,0)\), and one additional corner \((1/4,-1/4,1/4)\). Its convex hull consists of two tetrahedra of weights \(4/5,1/5\) sharing the side in \(y=0\). With \(L=z\) one gets \(\mu=21/80\), \(\nu=17/160\), \(D=1/10\), and \(DA=B^2=1/400\).

## If some of the other heights are known

For cell \(j\), let \(p_j,q_j\) be the sum and sum of squares of the known base heights. Count the remaining unknown heights by \(k_j\), regardless of whether they are positive. With \(d_j=k_j/(k_j+1)\), \(D=\sum_jw_jd_j\), put

$$
P_0=\sum_j w_j\frac{p_j}{k_j+1},\qquad
Q_0=\sum_j w_j\left(q_j+\frac{p_j^2}{k_j+1}\right).
$$

Then \((B-P_0)^2\le D(A-Q_0)\). Indeed, for \(k_j>0\) the unknown squares sum to at least \((S_j-p_j)^2/k_j\). Complete the square in \(S_j\) and apply weighted Cauchy–Schwarz. Cells with \(k_j=0\) contribute \(S_j=p_j\) and \(S_j^2+Q_j=p_j^2+q_j\) exactly. With \(D>0\), equality holds exactly when the unknown heights in each cell are all \((c-p_j)/(k_j+1)\) for one common \(c\).

Nonnegativity gives a tighter family of linear tests for fixed known heights. For each real \(t\),

$$
A\ \ge\ 2tB+\sum_j w_j
 \left[q_j+p_j^2-2tp_j-d_j\bigl(\max(0,t-p_j)\bigr)^2\right].
$$

To prove it, minimize \(S_j^2+Q_j-2tS_j\) in each cell over its nonnegative unknown heights. Its minimum occurs when each unknown equals \(\max(0,t-p_j)/(k_j+1)\). That condition in every cell of positive weight also characterizes equality. The same physical corner must of course have the same value wherever it occurs. These tests use only the uniform volume distribution and supporting-face geometry.

The standalone checker calculates the moments for the two-cell equality example, a tetrahedron, and eight different triangulations of a cube. It independently integrates over tetrahedra based at interior points and checks both the quadratic inequality and the linear tests in exact arithmetic. [Run the example checker](check_marked_fan_axial.py)
