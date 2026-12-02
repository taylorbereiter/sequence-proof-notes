# Every Gömböcedron leaves more than one-eleventh of its volume outside every tetrahedron

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Let \(P\) be a uniform, full-dimensional convex polyhedron in three dimensions with a single strictly stable face and a single strictly unstable vertex about its volume centroid. For every tetrahedron \(T\subseteq P\),

\[
|T| < \frac{10}{11}|P|.
\]

The four points can lie anywhere in the solid. Their tetrahedron may have any proportions, and \(P\) may have any number of edges. The [single-unstable theorem](tetrahedral-volume-sections.md) gives \(16/17\) without a hypothesis on stable equilibria. A [separate theorem](four-peaks-from-tetrahedral-mass.md) gives stronger thresholds when the tetrahedron is regular or has bounded distortion.

## One physical center for every cut

Suppose a tetrahedron \(T\) occupied at least \(10/11\) of \(P\). Its volume is positive. Set \(E=1/10\), an upper bound on \(|P|/|T|-1\). Represent \(T\) by an affine image of the regular reference tetrahedron with corners \(v_0=(1,1,1),v_1=(1,-1,-1),v_2=(-1,1,-1),v_3=(-1,-1,1)\). Work in these reference coordinates. Write \(g\) for the preimage of the volume centroid, \(M=A^\mathsf TA\) for the Gram matrix of the physical linear map \(A\), and \(h=Mg\). The difference of squared physical distances to the centroid is linear in the six independent entries of \(M\) and the three entries of \(h\):

\[
D(z,v)=z^\mathsf TMz-v^\mathsf TMv-2(z-v)\cdot h.
\]

The common variable \(h\) enforces a single physical reference point across all cuts. Permute the four vertices so their squared distances to this point are in decreasing order. Regular tetrahedral symmetry allows this in the stated reference coordinates. Rescale \(M,h\) together so that \(\mathrm{tr}(M)=1\).

For the barycentric coordinates \(\lambda_i\) of \(T\), put \(a_i=-\min_{x\in P}\lambda_i(x)\). The four deepest outward pyramids have disjoint interiors, so \(\sum_i a_i\le E\). If index \(i\) is \(k\)-th in decreasing order of depth, then \(\lambda_i(x)\ge-E/k\) on \(P\). Also \(\sum_i[-\lambda_i(x)]_+\le E\), by taking the convex hull of \(T\) with \(x\). The computation covers all 24 orders of these depths, including ties. [Shared facet volumes and covariance comparison](shared-facet-volumes.md)

The inscribed-simplex centroid inequalities give \(|\lambda_i(g)-1/4|\le E/4\). The four barycentric deviations sum to zero. The extreme deviations have two entries \(+E/4\) and two entries \(-E/4\), which in our regular reference coordinates give the six points \(\pm E e_i\) on the three coordinate axes. Thus \(h\) lies in the convex hull of the six columns \(\pm E M e_i\). In any direction \(u\), at least one of those columns has dot product with \(u\) at least \(u\cdot h\). We can check these six alternatives separately. We also use the necessary linear bounds

\[
2|u\cdot h|\le E\,[k\,u^\mathsf TM u+\mathrm{tr}(M)/k],\qquad k>0 .
\]

These follow from Cauchy–Schwarz in the \(M\) metric, \(|g|\le E\), and arithmetic–geometric mean. [Centroid inequalities](ten-percent-centroid.md)

The tetrahedron is enclosed in \(P\), and \(P\) in turn is enclosed in a translate of \((1+E)T\). By monotonicity of unnormalized uniform covariance under inclusion, and the physical covariance bound for a body with one stable and one unstable equilibrium, the largest eigenvalue of \(M\) is at most \(b=81(1+E)^5\) times its smallest. Here we used that the reference regular tetrahedron has scalar covariance. In particular,

\[
(1+2b)u^\mathsf TM u\ \ge\ |u|^2\,\mathrm{tr}(M).
\]

All proof orders use this or a weaker numerical inequality. In three early orders the stored coefficient uses \(81(1+15E+40E^2+40E^3)\), which the checker verifies is at least \(b\) at \(E=1/10\). [Physical covariance bound](affine-spectral-covariance.md) · [Translated enclosing simplex](shared-facet-volumes.md)

## Two maxima separated by a section

Partition the four vertices into nonempty sets \(I,J\), and cut by the plane \(\sum_{i\in I}\lambda_i=t\) with \(0<t<1\). The individual lower bounds for \(\lambda_i\) and the total negative mass bound give a polygon containing the actual section. The latter bound is equivalent to \(\sum_{i\in S}\lambda_i\ge-E\) for every proper nonempty subset \(S\). Every coefficient and every polygon vertex used in this calculation is rational.

Among the vertices in each group, choose the farthest in the fixed physical ordering. Let \(v\) be the nearer of the two chosen vertices. If \(D(z,v)<0\) for every corner of the enclosing polygon, convexity in \(z\) gives the strict inequality on the entire actual section. Maximizing squared distance on each closed side of the plane then produces two distinct local maxima, since each witness is farther than every point of the section. A local maximum over a convex polyhedron is a vertex by strict convexity. The derivative into each edge is strictly negative, since a zero derivative would give strict quadratic increase. These are two strictly unstable corners. Therefore in a solid with a single such corner, each cut must have at least one polygon vertex with \(D(z,v)\ge0\).

## Exact contradiction

The verifier tests the failure alternatives jointly. Its initial linear inequalities include the radius ordering, the directional centroid and covariance bounds above, and nonnegativity of \(u^\mathsf TM u\) in listed integer directions. A branch either imposes a further nonnegative quadratic form, checks all six alternatives for the support of the possible centroid, or enumerates every vertex of a section polygon for the required failed cut. At every leaf a list of positive rational weights combines the branch's nonnegative rows to \(-\mathrm{tr}(M)\). This contradicts \(\mathrm{tr}(M)>0\). No floating-point sign or optimization status is needed for the proof.

The independent checker regenerates the polygons by rational halfplane clipping; the discovery code used intersections of boundary-line pairs. It covers all 24 depth orders, 23,476 internal nodes and 67,639 rational contradictions. Extract the [exact certificates and standalone checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/one-eleventh-outside.zip) and run

~~~sh
python -B -S check_ten_eleven_tetra.py
~~~

As a reproducible comparison, the largest vertex tetrahedron meets the \(10/11\) threshold on 69 of the 553 canonical integer-coordinate specimens remaining after the whole-layout exclusions of 429 and 605. It meets \(16/17\) on 23. Volume fractions persist under every invertible affine map, so this test applies to each corresponding affine family. Prior work already checked these particular families for unstable corners. The theorem above also covers other solids containing a tetrahedron of the stated size. The seventeen-edge census and general edge bounds are unchanged by this theorem. [Seed realizations](affine-peak-atlas.md) · [553-layout census](optimal-volume-templates.md)
