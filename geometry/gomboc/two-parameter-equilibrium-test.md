# An exact two-parameter equilibrium test for every remaining seventeen-edge layout

Research directed by Taylor Bereiter. Proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** On each of the 549 remaining ten-vertex layouts, fix ten of the eleven affine shape coordinates as described below, and four of the five normalized metric parameters. For rational fixed inputs, the existence of a nondegenerate mono-monostatic realization among **all** admissible values of the two remaining parameters is decidable by univariate real-root isolation of rational polynomials of degree at most six and rational sign tests. The fourteen fixed parameters still range continuously. [Global charts for all 549 layouts](chain-chart-atlas.md)

## A moving last corner

Choose the published attachment order and hold the first five volume ratios and all five additional coefficients fixed. Write \(t>0\) for the last ratio. At the final attachment all previously placed vertices are fixed. In the formula for the new vertex, the coefficients of its three base corners sum to \(1+t\). A coefficient determined by a previously fixed face plane is proportional to \(t\); a chosen barycentric coefficient multiplied by \(1+t\) is affine in \(t\). The remaining coefficient follows by subtraction. The new vertex is affine in \(t\) and every other vertex is fixed. This also holds for the coordinate convention that fixes chosen coefficients after multiplication by \(1+t\). [Explicit formulas for one 172-layout family](chain19-coordinates.md)

Every signed four-corner determinant is affine in \(t\). These determinants test cell orientations, support and the strict cyclic orders of the physical face polygons. For the last test use an ordered triple on a face against a vertex outside it. Any omitted eighth cell must have its genuine orientation and contributes to the mass. Subdivide at the roots of nonconstant determinants used in the tests and retain the valid geometric intervals. Identically satisfied coplanarities are permitted. Degenerate fixed data that never arise from a genuine realization can be discarded.

On a valid interval write the centroid as \(g=m/V\), where \(V>0\) is the sum of positive tetrahedral volumes, including the eighth cell if present. On this interval \(V\) has degree at most one and each component of \(m\) degree at most two. Indeed each tetrahedron has affine signed volume and a centroid affine in its corners. An outward normal \(N_f\) to a face and its uncentered support value \(h_f\) can also be chosen affine using a fixed triple of corners on the face. Its centered support numerator \(H_f=Vh_f-N_f\cdot m\) is positive and has degree at most two. Indeed, \(4H_f=\sum_T V_T\sum_{i\in T}(h_f-N_f\cdot x_i)\). Each parenthesis is a signed four-point determinant or zero, hence affine in the moving corner. Each \(V_T\) is affine on the valid interval.

## A free metric parameter

Normalize the physical metric by a positive scalar so its first diagonal entry is one. Fix its upper positive definite two-by-two block \(B\) and the first two entries \(b\) of its third column. That is four free parameters. Every positive definite extension is uniquely

\[
M(\theta)=
\begin{pmatrix}B&b\\ b^T& b^TB^{-1}b+\theta\end{pmatrix},
\qquad \theta>0 .
\]

This follows by completing a square. Both \(M\) and its adjugate are affine in \(\theta\), since a single matrix entry varies.

At vertex \(i\), each adjacent comparison has the sign of

\[
(Vx_i-m)^TM(\theta)(x_j-x_i).
\]

For the face comparisons, the centered polar vertex is \(q_f=VN_f/H_f\) with dual metric \(M^{-1}\). Along an incident dual edge from \(f\) to \(e\), the sign of \(q_f^T M^{-1}(q_e-q_f)\) is the sign of

\[
H_f N_f^T\operatorname{adj}(M)N_e-H_e N_f^T\operatorname{adj}(M)N_f.
\]

All omitted denominators are positive on the valid domain. The resulting comparison polynomials have the form \(A_i(t)+\theta B_i(t)\), with degrees in \(t\) at most three for corners and four for faces. The face degree drops to three using a direct edge test. For an oriented edge of the face choose a fixed endpoint \(a\), and let \(e\) be the edge vector from it. Remember the cyclic orientation sign if this reverses the edge. Let \(p\) be the metric-perpendicular foot from the centroid onto the face. Since \(p-g\) is parallel to \(\operatorname{adj}(M)N_f\), the oriented edge test for \(p\) has the sign of
\[
(\operatorname{adj}(M)N_f)\cdot\bigl(e\times(m-Va)\bigr)
\]
up to the known orientation sign. Indeed \(e\times(p-a)\) is parallel to the face normal, and its dot product with \(\operatorname{adj}(M)N_f\) determines which side of the edge contains the foot. The quadratic coefficient of \(m\) is parallel to the moving vertex's velocity: in each tetrahedron the only quadratic term in its first moment is a scalar times that velocity. If the edge varies, its velocity is also parallel to the moving vertex's velocity. Thus the cubic coefficient of \(e\times(m-Va)\) vanishes; the cross product has degree at most two. Multiplication by the affine normal gives at most degree three overall. In the event construction below, use these edge signs for every face and orient them so positive means the foot lies outside the edge. The corner and face signs now both have degree at most three in \(t\), and are affine in \(\theta\). Each of the 17 physical edges supplies two primal comparisons and two face comparisons, for a total of 68.

A vertex is strictly unstable precisely when all its comparisons are negative. Applying the same condition to a polar vertex gives a strictly stable physical face. Replacing strict negativity with nonpositivity gives the respective weak counts. Require both the strict and the weak counts to equal one in each class. An extra weak vertex records a radial supporting plane through one of its incident edges. An extra weak face records the perpendicular foot on its boundary. Every degenerate equilibrium has one of these descriptions: its smallest incident face is a vertex, or it is interior to an edge and its radial supporting plane contains a physical facet. The equilibrium index formula then also gives zero saddles.

## Reduction to one variable

For every comparison collect the nonzero polynomials \(A_i,B_i\). For every pair also collect the nonzero polynomials

\[
A_iB_j-A_jB_i.
\]

Their degrees are at most six. Between two consecutive positive roots of this collection and the geometric test polynomials, signs of the coefficients are constant. Each moving threshold \(-A_i/B_i\) keeps its sign, and their order is unchanged, including any ties that hold identically. Consequently one rational sample of \(t\) represents the whole interval. At that sample, sort the positive rational thresholds in \(\theta\) and test the intervening open intervals. Constant and identically zero comparisons keep their actual signs. The tails of both positive parameter axes are included.

For the **existence** question this covers all possibilities, including a prospective solution located on an event line. A solid with only nondegenerate equilibria has the same equilibrium counts in a neighborhood of its shape and metric. For example, each strict extremum is certified by finitely many strict inequalities, while each feature that is not a weak extremum has a strictly positive adjacent comparison. A qualifying point would therefore have qualifying neighbors off all the nonidentical event lines. No analogous claim is needed for a search for degenerate equilibria.

As a positive control, the metric comparisons at the identity recovered exactly one strict and one weak equilibrium in each class on the project's [278-edge solid](E278.json). The accompanying Python routine implements the entire positive metric sweep at a fixed rational shape and fixed \(B,b\). The joint decision above specifies which shape-ratio samples suffice; this note does not report an exhaustive calculation over the other fourteen real parameters. A separate certified computation covered three whole two-parameter examples, one of which allows both variables to range from zero to infinity. [Exact metric-sweep code](metric_line.py) · [Three two-parameter proofs and checker](chain19-stretch.md)
