# A three-edge corner of a one-rest, one-tip solid leaves more than a quarter behind

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Let \(P\) be a full-dimensional convex polyhedron of uniform density with exactly one strictly stable face and one strictly unstable vertex about its center of mass. Choose any corner \(a\) where three edges meet and cut through its three neighbors. The tetrahedron removed occupies **strictly less than three-quarters** of the original volume. The convex hull of the remaining vertices retains strictly more than one-quarter.

There is a second conclusion with just the one-unstable-vertex assumption. If this tetrahedron occupies at least three-quarters of \(P\), its apex \(a\) must be strictly closer to the full body's center of mass than all three of its neighbors. Both results permit arbitrary numbers of faces, vertices and edges. [Standalone proof, data and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-simple-corner-three-quarters.zip)

## The farthest remaining vertex must point uphill to the apex

Let \(g\) be the center of mass. At a vertex \(x\), if a neighbor \(y\) is no farther from \(g\), then

\[
 2(x-g)\cdot(y-x)=|y-g|^2-|x-g|^2-|y-x|^2<0 .
\]

In particular, if \(a\) is at least as far from \(g\) as each neighbor, it is strictly unstable. Suppose it is the only strictly unstable vertex. Choose a farthest vertex among all vertices other than \(a\). Every direction from that vertex to any vertex except \(a\) has strictly negative initial radial derivative. The vertex must have a neighbor with nonnegative derivative, since otherwise it would be a second strictly unstable vertex. Its neighbor in such a direction can only be \(a\). The argument applies to every tie for the farthest remaining vertex.

It follows that the largest radius among all remaining vertices is attained among the three neighbors of \(a\). Any of those neighbors having that largest radius, say \(v_1\), obeys

\[
 (v_1-g)\cdot(a-v_1)\ \ge\ 0 .
\]

This is a linear inequality in the six metric entries and three common-center coordinates of the earlier proof. In its reference coordinates the inequality reads \((Mv_1-h)\cdot(v_0-v_1)\ge0\), with \(v_0=a\) and \(h=Mg\). This extra row closes the farthest-rank case.

For the details of the finite reduction, write \(e=|P|/|T|-1\). Order the four corners by decreasing physical distance, breaking ties arbitrarily. The previous seven-ninths theorem covers \(e\le2/7\). For \(2/7<e\le1/3\) the centroid displacement variable \(D\) satisfies \(D\ge3((1+e)^{1/3}-1)>131/500\), since \((1+131/1500)^3<9/7\). The four triangles of the centroid-direction partition cover all possibilities. At farthest rank, the three outer triangles yield 1,066, 1,377 and 65 inferences using the new inequality. The middle triangle needs 13,217 inferences with the original inequalities. The two middle distance ranks were already impossible for \(e\le1/3\). Only the nearest rank remains under the one-unstable assumption. A tie there permits a middle rank and is excluded too. [Seven-ninths theorem, cap inequalities and centroid partition](simple-corner-seven-ninths.md) · [Middle distance ranks](simple-corner-radius-rank.md)

## Bounding the metric when there is also one stable face

Place the tetrahedron \(T\) at the reference vertices \((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\) and write \(M=A^\mathsf T A\), where \(A\) sends reference displacements to physical ones. The physical body sits between the physical \(T\) and its enlargement \(H=(1+E)T-Ea\) for \(E=1/3\).

Let \(\Sigma\) denote uniform volume covariance in physical coordinates and \(m=|T|/|P|\). In each direction the centered second moment minimizes the integral of squared deviations over the choice of its center. Inclusion and the explicit rescaling of \(T\) give the matrix bounds

\[
 m\Sigma_T\ \preceq\ \Sigma_P\ \preceq\
 m(1+E)^5\Sigma_T .
\]

For the lower bound, minimize the integral on the smaller set \(T\). For the upper bound, integrate on \(P\) about the center of \(H\) and enlarge to \(H\). Three powers come from volume and two from squared displacements.

A homogeneous body with one strictly stable face and one strictly unstable vertex has largest to smallest principal standard deviation at most nine. The covariance eigenvalue ratio is therefore at most 81. It follows from the displayed bounds that the eigenvalue ratio of \(\Sigma_T\) is at most \(81(1+E)^5\). The reference tetrahedron has scalar covariance by symmetry, so \(\Sigma_T\) has eigenvalues proportional to the eigenvalues of \(AA^\mathsf T\), also the eigenvalues of \(M\). In particular,

\[
 d^\mathsf TMd\ \ge\ \frac{|d|^2\operatorname{tr}M}{243(1+E)^5}
 \quad\hbox{for every vector }d .
\]

This is another linear constraint on \(M\) for each test direction. [Proof of the principal standard deviation bound](affine-spectral-covariance.md)

For nearest rank the earlier proof already handles the middle triangle and the triangle where the first centroid-direction component is at least one-half, all the way to \(e=1/3\). On the two remaining triangles, the new covariance rows yield exact contradictions in 36,931 and 20,559 inferences. Thus nearest rank is impossible too. This proves the strict three-quarter bound, including ties and equality at the stated volume.

## Reproduction and scope

Extract the archive and run the standard-library checker with assertions enabled.

~~~console
python -B -S check_three_quarter_ears.py
~~~

Including the prerequisites, the replay covers 102,440 inferences and 52,479 terminal rational contradictions. It reconstructs the relevant halfspaces, edge partitions, metric and centroid comparisons, covariance bounds, and the uphill row, then checks all branches with rational arithmetic.

Among 553 frozen seventeen-edge reference solids, 501 have at least one three-edge corner occupying three-quarters or more. The seven-ninths condition detects 443 of the same examples. The additional 58 detections extend to every invertible affine image of their respective reference solids because volume fractions are invariant. Earlier arguments already exclude these particular affine families. The test constrains other realizations of every such layout as well. The minimum edge count remains open. [Reference realizations and earlier affine exclusions](affine-peak-atlas.md)
