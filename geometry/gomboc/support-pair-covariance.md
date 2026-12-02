# Sharp axial variance and simultaneous restrictions on pairs of vertices

Research directed by Taylor Bereiter. Proof development, independent derivations and exact computation with OpenAI Codex. December 3, 2026. Research preprint awaiting external mathematical review.

Let a point \(X\) be uniformly distributed on a full-dimensional convex body \(P\subset\mathbb R^d\), \(d\ge2\), with centroid zero and covariance \(\Sigma\). Write \([-b,a]\) for the actual range of a nonzero linear functional \(\ell\). Then

\[
 (d+1)(d+2)\operatorname{Var}(\ell X)
 \ \ge\ a^2+b^2+\frac{(a-b)^2}{d-1}. \tag{1}
\]

The lower bound is attained for every permissible pair of supporting heights. In three dimensions it reads \(40\operatorname{Var}(\ell X)\ge (a+b)^2+2(a-b)^2\). Fixing only the width recovers the sharp symmetric double-cone lower bound in Izmestiev's Lemma 6.4. That lemma also gives a sharp cylinder upper bound at fixed width. The result here keeps the location of the centroid in the projection and gives a comparison for every convex function. [Izmestiev, *Matching centroids by a projective transformation*](https://doi.org/10.1007/s10711-023-00789-9)

The companion fixes the area of a true supporting face as well. Its sharp minimizing section profile gives an additional term depending on that face's volume fraction. For a seventeen-edge candidate with \(S_0>7/3\), the resulting row bound is \(\sum_i B_{00i}>29/6+(5/27)b_0\). Here \(b_0\) is the proportion of the volume in the pyramid from the centroid to the stable face. [Marked supporting face and its exact extremizer](support-base-moment.md)

## The two sharp projection laws

Normalize the projected coordinate to \(z\in[0,1]\), with mean \(\mu=b/(a+b)\). Let \(f^{d-1}\) be its probability density. Brunn's section theorem makes \(f\) nonnegative and concave in the interval interior. Radial contraction towards either supporting endpoint puts the mean in \([1/(d+1),d/(d+1)]\). For example the top \(s\)-fraction of the height contains a contracted body of volume fraction \(s^d\), and integrating this estimate gives the lower mean bound. The bottom endpoint gives the upper bound. [Brunn's principle, Theorem A](https://webs.um.es/jesus.yepes/publicaciones_files/paper_grunbaum.pdf)

Set \(c=((d+1)\mu-1)/(d-1)\). For \(0<c<1\), put \(T_c(z)=\min(z/c,(1-z)/(1-c))\). The probability density \(dT_c^{d-1}\) has the given mean. On \((0,c)\) the ratio \(f(z)/z\) is nonincreasing by concavity. On \((c,1)\) the ratio \(f(z)/(1-z)\) is nondecreasing. The difference \(f^{d-1}-dT_c^{d-1}\) therefore has its negative values in one interval. If it differs from zero on a set of positive measure, equality of mass and first moment forces positive mass differences on both sides. Subtract from any convex test function its secant through the two crossing points. The remainder has the sign of the density difference, so its integral against that difference is nonnegative. For \(c=0,1\) the one-sided ratio is monotone on the entire interval, and equality of both moments forces the densities to coincide. Thus the matching tent gives the minimum in convex order.

For an upper comparison take a normalized density proportional to \((A(1-z)+Bz)^{d-1}\), \(A,B\ge0\), with the same mean. Such a pair exists by continuity between the two endpoint means. The difference of the two density roots is concave, so the positive values of the density difference form one interval. The same secant argument now bounds the true expectation above. Homothetic cone sections on either side of a common base give the tent law. Parallel homothetic sections with affine scale give the upper law. This upper comparison also appears in our earlier note on retained centroids. [Retained centroid and frustum comparison](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/retained-centroid-frustum.md)

To evaluate the lower comparator, at the two endpoints take simplex vertex heights \(-b,a\), and take its other \(d-1\) vertex heights equal to \((b-a)/(d-1)\). This level lies between the endpoints by the mean bounds. Such a nondegenerate simplex exists, also at the two limiting parameter values. Its lower sections and upper sections each shrink homothetically from the intermediate section toward the corresponding endpoint, giving the matching tent law. For a uniform point in a \(d\)-simplex with centered vertex heights \(h_i\), the barycentric second-moment identity gives \(\mathbb E[\ell^2]=\sum_i h_i^2/((d+1)(d+2))\). This proves (1) and sharpness. Equivalently, the checker integrates the two pieces directly.

In three dimensions the upper comparator has section-area density proportional to \((1+(s-1)z)^2\), \(0\le s\le\infty\), and

\[
 \mu=\frac{3s^2+2s+1}{4(s^2+s+1)},\qquad
 \mathbb E[Z^2]\le\frac{6s^2+3s+1}{10(s^2+s+1)} .
\]

Subtract \(\mu^2\) and multiply by \((a+b)^2\) to obtain the upper variance in the original units. The limiting formula at \(s=\infty\) uses reflection \(z\mapsto1-z\).

## A matrix inequality for any two points of a uniform solid

For every \(x,y\in P\) in three dimensions,

\[
 120\Sigma\succeq 3(x-y)(x-y)^{\mathsf T}+2(x+y)(x+y)^{\mathsf T}. \tag{2}
\]

Fix a projection with endpoints \(-b,a\) and write \(A=\ell x\), \(B=\ell y\). The expression \(3(A-B)^2+2(A+B)^2\) is separately convex in \(A,B\), so its maximum on the rectangle is at a pair of endpoints. Multiplying (1) by \(120/40\) gives the lower bound \(3(3a^2-2ab+3b^2)\) for \(120\operatorname{Var}\). Its excess over the mixed-endpoint expression is \(4(a-b)^2\). At equal endpoints the excess is \((a-3b)^2\) or \((b-3a)^2\). Since the projection was arbitrary, (2) follows. At symmetric endpoints the first coefficient \(3\) is sharp, taking opposite tips of a symmetric double cone. The coefficient \(2\) is sharp by taking \(x=y\) at the tip of an ordinary cone. The latter is also a limiting case for distinct points.

For any list of polar normals \(q_i\), write \(C_{ij}=q_i^{\mathsf T}\Sigma q_j\) and let \(D_x\) be the column with entries \(q_i\cdot x\). The Schur complement translates (2) into a single linear matrix inequality

\[
 \begin{pmatrix}
 120C&D_x-D_y&D_x+D_y\\
 (D_x-D_y)^{\mathsf T}&1/3&0\\
 (D_x+D_y)^{\mathsf T}&0&1/2
 \end{pmatrix}\succeq0. \tag{3}
\]

Nine polar normals produce an \(11\)-by-\(11\) matrix. All 45 distinct pairs of ten physical vertices can be imposed together using the same \(C\) and support columns. Repeated pairs also hold. Support columns in this statement are in the normalization \(q_i\cdot x=1\) on their owning facet.

## Every direction along the start of a polar edge

Let centered physical facet normals \(q_0,q_1\) satisfy \(q_i\cdot x\le1\), and suppose their facets meet. Write \(q_t=(1-t)q_0+tq_1\) and \(S_t=-\min_P q_t\cdot x\). The upper support is exactly one along the whole segment. A minimizing vertex for \(q_0\) gives \(S_t\ge(1-t)S_0-t\).

If \(S_0>7/3\), all \(t\in[0,1/5]\) have \(S_t>5/3\). The maximum of \(3z^2+2z+3\) on \([-S_t,1]\) is attained at the negative endpoint, since \(3S_t^2-2S_t+3>8\). Equation (1) therefore gives, simultaneously for every physical point \(x\),

\[
 40\,q_t^{\mathsf T}\Sigma q_t\ \ge\ 3(q_t\cdot x)^2+2(q_t\cdot x)+3
 \quad (0\le t\le1/5). \tag{4}
\]

More generally \(S_0>S_*>5/3\) permits the closed interval through \(t=(S_*-5/3)/(S_*+1)\). For an actual geometry each side of (4) is a quadratic in \(t\), so checking both endpoints and a possible interior minimum certifies the full interval. At the source, \(q_0^{\mathsf T}\Sigma q_0>11/30\). The threshold \(7/3\) is an input from a separate result about seventeen-edge candidates; the present note proves the conditional statement for any uniform solid. [Stable-face support width](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/stable-face-support-width.md)

## The same moments on the boundary

For each physical facet \(i\), write \(b_i=\operatorname{vol}(\operatorname{conv}(0,F_i))/\operatorname{vol}(P)\), and let \(\mathbb E_i\) denote expectation in its uniform area measure. Put \(L_h(x)=1-q_h\cdot x\),
\(W_{hi}=3b_i\mathbb E_i L_h\), and \(B_{hki}=3b_i\mathbb E_i[L_hL_k]\). The divergence of the vector field \(x L_hL_k\), integrated in \(P\), gives

\[
 \sum_i B_{hki}=3+5C_{hk}. \tag{5}
\]

Indeed, the divergence is \(5L_hL_k-L_h-L_k\), while the centered body has \(\mathbb E L_h=1\). At a root with \(S_0>7/3\), (5) therefore gives \(\sum_iB_{00i}>29/6\). Each \(B_{\cdot\cdot i}\) is a positive semidefinite matrix of pairwise slack moments. On actual support planes it can be formed from ordinary polygon area integration. In a formulation already carrying these boundary variables, the top-left block of (3) is exactly \(24\sum_i B_{\cdot\cdot i}-72\mathbf1\mathbf1^{\mathsf T}\); the auxiliary covariance variables can thus be eliminated entirely.

When facets \(h\ne i\) meet, \(L_h\) has actual minimum zero over \(F_i\). Its maximum there is positive. Applying the planar form of (1) gives \(\mathbb E_i L_h^2\ge(9/8)(\mathbb E_i L_h)^2\). Indeed, with normalized mean \(\nu\in[1/3,2/3]\), the lower variance divided by the squared mean is \((6\nu^2-6\nu+2)/(12\nu^2)\), minimized at \(2/3\). Thus \(B_{hhi}\ge(9/8)W_{hi}^2/(3b_i)\). An edge in the minimum set gives strictness, since equality would require the increasing triangular marginal with zero length at its minimum, whereas the facet polygon has a positive-length edge there.

On a triangular facet \(i\), a distinct neighboring wall \(h\) has slack equal to a positive scalar times one barycentric coordinate. For two neighbors \(h,k\) along different edges, triangular barycentric moments give

\[
 B_{hhi}=\frac32\,\frac{W_{hi}^2}{3b_i},\qquad
 B_{hki}=\frac34\,\frac{W_{hi}W_{ki}}{3b_i}.
\]

## Reproduction and scope

Run from the extracted directory:

```
python -B -S check.py
python -B -S check_support_base.py
```

The proof is analytic. The standard-library checker verifies the moment formulas and tests their implementation on 549 fixed rational ten-corner polyhedra. It computes the covariance independently from their vertex tetrahedralizations and checks moments again using a new fan from the calculated volume centroid to the faces. Integer principal minors test 30,195 covariance matrices including repeated vertex pairs. There are 24,705 mixed boundary moment identities and 102,870 whole-interval corner tests on incident facet pairs whose source height meets the stated threshold. The input contains the labeled vertex coordinates, polygon cycles and volume partitions for the archived specimens. These are controlled examples for the formulas. All other realizations are covered by the analytic inequalities under the indicated hypotheses. This packet proves no additional complete layout exclusion and does not determine the minimum number of edges. [Original rational realization archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain-chart-atlas.zip)

[Download the proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-axial-and-marked-facet-covariance.zip)
