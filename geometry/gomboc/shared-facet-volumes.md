# Volume constraints shared by all faces of an inscribed tetrahedron

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026.

In the Gömböcedron search a tetrahedron may be known to contain a substantial part of the uniform solid. Individual estimates allow each of its four faces to use the same remaining volume. The following joint estimate lets a search enforce all four limits simultaneously. The inequality is a classical consequence of mixed-volume monotonicity. We give an elementary geometric proof, a second test using the outer solid's actual faces, and exact measurements on the 17-edge atlas. [Mixed-volume monotonicity](https://doi.org/10.1016/j.aim.2017.08.032) · [Facet formula for mixed volumes](https://tropp.caltech.edu/notes/Tro18-Lectures-Convex-LN.pdf#page=157)

Let \(T\subseteq P\) be a full-dimensional simplex in a compact convex body. Normalize the volume of \(T\) to one and write \(E=|P|/|T|-1\). Its barycentric coordinates \(\lambda_i\) equal one at vertex \(i\) and zero at the opposite facet. Put \(h_i=-\min_{x\in P}\lambda_i(x)\), which is nonnegative because \(T\subseteq P\). Then

\[
\sum_i h_i\le E .
\]

**Proof.** For each \(h_i>0\), take \(x_i\in P\) attaining that depth. Its pyramid on the opposite facet \(F_i\) has volume \(h_i|T|\). A point in the interior of the pyramid has the form \(y=(1-t)b+tx_i\) with \(0<t<1\) and \(b\) in the relative interior of \(F_i\). Then \(-\lambda_i(y)/h_i=t\). For every other positive \(h_j\), the number \(-\lambda_j(y)/h_j\) is strictly smaller than \(t\), since \(\lambda_j(b)>0\) and \(-\lambda_j(x_i)\le h_j\). The pyramid interiors are disjoint, with a unique maximizing facet index on each. They are outside \(T\) and contained in \(P\). Summing their volumes proves the inequality in every dimension. Extending a simplex along one edge attains equality.

In particular the \(k\)-th deepest facet has \(h_i\le E/k\). The inequalities \(\lambda_i\ge-h_i\) enclose \(P\) in a translate of \((1+\sum h_i)T\). For volume certificates one can choose any actual corner on the exterior side of each face and sum the corresponding nonnegative pyramid volumes. The sum is still a lower bound on the extra volume, even when those particular pyramids overlap. The proof uses the larger, maximizing pyramids.

The enclosing simplex also constrains physical distortion. Write \(\Sigma_K\) for uniform volume covariance. The matrix \(|K|\Sigma_K\) is monotone under inclusion: in any direction its quadratic form is the minimum, over reference locations, of the unnormalized squared projection integral. Apply this to \(T\subseteq P\subseteq T'\), the enclosing translated simplex. In three dimensions, with \(m=|T|/|P|\),

\[
m\Sigma_T\preceq\Sigma_P\preceq m(1+\sum_i h_i)^5\Sigma_T.
\]

The exponent is five because the volume integral has three spatial dimensions and a quadratic integrand. In a solid with one stable and one unstable equilibrium the ratio of extreme principal standard deviations is at most nine. The corresponding ratio for any inscribed tetrahedron is therefore at most \(9(1+E)^{5/2}\). [Physical covariance bound](affine-spectral-covariance.md)

## Using the physical faces of the outer polyhedron

In dimension three let \(A\) be the sum of the largest outward pyramid volumes at the faces of \(T\), in actual volume units. For each face of \(P\), take that face as a base and choose the corner of \(T\) giving its **smallest** pyramid volume. Write \(B\) for the sum of these minima. Both are computed by determinants once the vertices are specified, including when an outer face has more than three corners. Define

\[
W_0=|T|,\quad W_1=|T|+A,\quad W_2=|P|-B,\quad W_3=|P|.
\]

These are the four mixed volumes \(V(T,T,T),V(T,T,P),V(T,P,P),V(P,P,P)\), respectively. For example, \(V(T,T,P)-|T|\) is the sum over the faces of \(T\) of face area times the increase in the supporting-plane distance, divided by three. The same support formula applied at the faces of \(P\) gives \(|P|-V(T,P,P)=B\). Monotonicity gives \(W_1\le W_2\), or \(A+B\le |P|-|T|\). Alexandrov–Fenchel also gives \(W_1^2\ge W_0W_2\) and \(W_2^2\ge W_1W_3\). These identities and inequalities apply to a convex union of tetrahedra as the inner polytope as well. [Facet representation](https://tropp.caltech.edu/notes/Tro18-Lectures-Convex-LN.pdf#page=157) · [Alexandrov–Fenchel inequality](https://arxiv.org/abs/1811.08710)

## Tested effect on the search

We replayed these inequalities on all **107,124 nonflat vertex tetrahedra** in one integer-coordinate realization of each of the 553 remaining layouts at the census after the exclusions of 429 and 605. For each realization we also picked its largest vertex tetrahedron, breaking ties lexicographically. In 437 cases the rest of the solid extended beyond just one of its faces, in 95 cases beyond two, and in 21 cases beyond three.

As a baseline, the single deepest face yields the estimate \(|P|-|T|\ge |T|\max_i h_i\). Adding the outward volumes improves this estimate strictly on 116 of the 553 largest tetrahedra. Adding both the inward and outward terms improves it strictly on **546**. In **74** cases the joint estimate exceeds one and a half times the baseline, and in **18** it exceeds twice the baseline. These comparisons use actual input coordinates. They measure what the constraints can detect and leave the status of the 553 full layouts open. [Atlas construction](affine-peak-atlas.md) · [Current census](optimal-volume-templates.md)

Download the [exact checker and frozen input](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/shared-facet-volumes.zip) and run the following command after extraction.

~~~sh
python -B -S check_shared_facet_volumes.py
~~~
