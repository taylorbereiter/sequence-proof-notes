# A three-edge corner must leave more than one-fifth of the volume behind

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Let \(P\) be a full-dimensional convex polyhedron of uniform density with exactly one strictly unstable vertex about its center of mass. At any corner \(a\) where three edges meet, join its three neighbors by a triangle. The tetrahedron \(T\) between that triangle and \(a\) satisfies

\[
\frac{|T|}{|P|}<\frac45 .
\]

Here \(|\cdot|\) denotes volume. Removing the corner and taking the convex hull of the remaining vertices therefore leaves **more than one-fifth** of the original volume. The theorem permits any number of stable faces and any number of edges. The best possible constant is open. [Standalone proof, frozen data and exact checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-simple-corner-volume.zip)

## The two enclosing tetrahedra

Write \(\lambda_i\) for barycentric coordinates in \(T\). The three coordinates other than \(\lambda_a\) are nonnegative throughout \(P\), since the tangent cone at the corner is spanned by its three incident edges. The plane \(\lambda_a=0\) cuts off exactly \(T\). Let \(e=|P|/|T|-1\). For a point with \(\lambda_a=-t<0\), its cone on the opposite triangle has volume \(t|T|\) outside \(T\), so \(t\le e\). In particular, if \(e\le E=1/4\), the homothetic tetrahedron \(H=(1+E)T-Ev_a\) contains all of \(P\). [Geometric proof of the corner cut](simple-corner-centroid.md)

For \(i\ne a\) we also have \(\lambda_i(g)\ge1/4\) at the center of mass \(g\). Cone the solid from the neighbor \(v_i\). Each tetrahedron in the decomposition has mean coordinate at least \(1/4\), since one vertex has coordinate one and every other vertex has nonnegative coordinate. The sharp inscribed-simplex centroid bound gives \(\lambda_a(g)\ge(1-e)/4\). Consequently, if \(c\) is the centroid of \(T\), then

\[
g-c\ \in\ \operatorname{conv}\left(\{0\}\cup
\left\{\frac E4(v_j-v_a):j\ne a\right\}\right).
\]

This second tetrahedron constrains a *single* center shared by every distance comparison. [Inscribed-simplex centroid bound](ten-percent-centroid.md)

## Two groups of corners separated by low radial distance

Choose the four reference vertices \(v_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\) for \(T\). The reference centroid is zero. An affine realization gives a positive definite symmetric matrix \(M\) representing squared physical distances and a vector \(h=Mg\). In these coordinates the difference of squared distances from \(g\) at \(x\) and \(y\) is

\[
x^\mathsf TMx-y^\mathsf TMy-2(x-y)\cdot h .
\]

Order the four original vertices by decreasing physical distance from \(g\), breaking ties arbitrarily. Every permutation is available as a relabeling of the reference tetrahedron. We check its four possible apex ranks. The enlarged vertices are \(w_i=(1+E)v_i-Ev_a\).

Partition these four enlarged vertices into two nonempty groups. Take the lowest-numbered original corner from each group as a witness. Mark an interior point on each enlarged edge joining different groups. If the edge connects \(w_a\) to the enlarged version \(w_i\) of a witness \(v_i\), require that its marker lie strictly between \(w_a\) and \(v_i\). This ensures that both original witnesses stay on their designated sides. Edges with both ends in one group are uncut.

For a one-versus-three partition the three markers span a separating triangle. For two versus two, the markers form a simple quadrilateral with successive boundary segments in four distinct faces of \(H\). A diagonal between opposite markers lies in the interior of \(H\) apart from its endpoints, since those two markers lie in disjoint edges. The two triangles on this diagonal have disjoint interiors when their planes differ. In the coplanar case the quadrilateral is convex, since all four markers are extreme points of the section. Together the two triangles form a properly embedded disk separating the two groups.

If every marker has strictly smaller radius from \(g\) than both witnesses, the entire disk does too, by convexity of squared distance. On each closed side, squared distance attains a maximum on \(P\) away from the disk. Each maximizer is a strictly unstable vertex. Indeed it is a local maximum on \(P\), and the strictly positive quadratic term along a segment forces a negative initial radial derivative on every incident edge. Thus a body with only one strictly unstable vertex must fail every such marker test.

## Rational certificate

The checker uses nine real unknowns, the six independent entries of \(M\) and the three entries of \(h\). All squared-radius comparisons are linear in them. Each failed marker test supplies a finite list of possibilities. At least one marker is at least as far as the nearer of the two witnesses. The order of the original radii identifies that witness.

Three further sets of linear constraints control the common center.

* For every recorded direction \(b\), at least one allowed center vertex \(c_j=E(v_j-v_a)/4\), including \(c_a=0\), satisfies \(b\cdot h\le b^\mathsf TM c_j\). This follows from \(h\in\operatorname{conv}\{Mc_j\}\).
* The mean \(\bar c=-Ev_a/4\) of those four possible center vertices is at distance at most \(\sqrt3 E/4\) from every allowable center. Thus \((g-\bar c)^\mathsf TM(g-\bar c)\le(3E^2/16)\operatorname{tr}M\). Expanding the nonnegative squared \(M\)-norm of \(\sqrt t\,b\pm(g-\bar c)/\sqrt t\) gives the linear inequalities used in the verifier.
* Positivity of \(M\) gives \(b^\mathsf TMb\ge0\) on each recorded integer direction and \(\operatorname{tr}M>0\).

At each terminal contradiction, positive rational multiples of required inequalities sum to \(-\operatorname{tr}M\ge0\). A branching step combines the contradictions for every alternative of one failed test or one center-direction test. The standalone checker reconstructs the inequalities and verifies that the final contradiction has no outstanding assumptions, for all four ranks. Run \(\texttt{python -B -S verify_simple_ear_volume.py}\) after extracting the archive.

## Additional constraints on the retained solid

In affine coordinates \(a=0\), take the three neighbors as the basis vectors \(e_i\), \(i=1,2,3\), and put \(D_i=4g_i-1\). Each \(D_i\ge0\) and \(\sum_i D_i\le e\). The centroid and volume also obey

\[
1+e\ \le\ (1+D_1)(1+D_2)(1+D_3).
\]

Indeed let \(s(x)=\sum_i x_i/(1+D_i)\) in the positive orthant. Its mean on \(P\) is exactly \(3/4\). The simplex \(s\le b\) has volume \(b^3\prod_i(1+D_i)|T|\) and mean \(3b/4\). Choose \(b\) so this volume equals \(|P|\). Among subsets in the orthant of that volume, this simplex minimizes the integral of \(s\), because all omitted interior points have \(s\le b\) and all added exterior points have \(s\ge b\). Thus \(b\le1\), proving the inequality. The arithmetic-geometric mean inequality now gives \(\sum_iD_i\ge3((1+e)^{1/3}-1)\).

There is a further constraint on every point of the retained solid \(K=P\cap\{\sum x_i\ge1\}\). Suppose \(e>0\), write \(k\) for the centroid of \(K\), and let \(x\in K\) have height \(t=\sum_i x_i-1\). Then for some \(z\in K\),

\[
4e k=e x+t(e_1+e_2+e_3)+3(e-t)z .
\]

To prove this, triangulate the boundary of \(K\) and cone it to \(x\). Flat pieces have zero mass, allowing \(x\) anywhere on the boundary as well. The cone on the base triangle has volume \(t|T|\). Every tetrahedron includes \(x\). After accounting for \(x\) in all tetrahedra and the three other vertices of the distinguished base cone, the remaining volume-weighted sum of the other vertices is \(3(e-t)\) times a convex combination of points of \(K\). At \(t=e\) this term vanishes.

In particular \(4e k_i=e+(1+e)D_i\), by the centroid identity for \(P=T\cup K\), and each \(z_i\) is nonnegative. Hence \(e x_i+t\le e+(1+e)D_i\) for each \(i\). Reaching height \(e\) determines the point uniquely from the centroid. These constraints can be used to test refinements of the four-fifths threshold.

## Comparison on seventeen-edge shapes

Every ten-vertex polyhedron with seventeen edges has at least six three-edge corners. The sum of its degrees is 34, four above the minimum sum of 30. In the frozen census of 553 layouts, 230 have six such corners, 271 have seven, and 52 have eight. The theorem applies to every one of these **3,693** marked corners in every realization of its layout.

On the integer-coordinate reference realizations, the largest vertex tetrahedron, using lexicographic order to break ties, is a corner tetrahedron in 437 cases. In 390 of the 553 solids a corner tetrahedron occupies at least four-fifths of the volume. Volume ratios are affine invariant, so the condition also detects their full affine orbits. Earlier arguments had already excluded all of these particular reference orbits. Other geometries with the same incidence patterns remain open. Run \(\texttt{python -B -S ear_volume_atlas.py}\) to reproduce the comparison. [Reference solids and earlier exclusions](affine-peak-atlas.md) · [Previous tetrahedral volume comparison](shared-facet-volumes.md)
