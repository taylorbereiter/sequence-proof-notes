# Four tipping corners forced by a large regular tetrahedron

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2026. Research preprint awaiting external mathematical review.

**Theorem.** If a regular tetrahedron occupies more than \((\sqrt{10}-1)/3\) of the volume of a uniform convex polyhedron, the polyhedron has at least four distinct strictly unstable corners about its volume centroid. The threshold is about 72.08%. The inscribed tetrahedron may use any points of the solid. There is no restriction on the number of corners or on how the remaining material is distributed within the convex solid. The established results on equilibria of tetrahedra concern the tetrahedron itself. Here all four peaks persist in surrounding polyhedra satisfying the volume test. [Almádi, Dawson, Domokos and Regős, *On equilibria of tetrahedra*](https://arxiv.org/abs/2304.06984)

There is also a test for a stretched or sheared tetrahedron. Let \(E=|P|/|T|-1\), and let \(K\) be the largest divided by the smallest singular value of the linear map taking a regular tetrahedron to \(T\). Its four vertices can be labeled in any order. If

\[
K^2 < \frac{3+2E+E^2}{1+6E+4E^2},
\]

then \(P\) has at least four strictly unstable corners. For example, if the tetrahedron holds at least 80% of the volume, \(K^2<57/44\) suffices. At 90%, \(K^2<262/139\) suffices. Accordingly, a candidate with only one unstable vertex must obey the reverse weak inequality for every inscribed tetrahedron. The thresholds are sufficient bounds. Their optimality is open.

## How one test point constrains the center of mass

First use the regular tetrahedron with vertices the four standard coordinate vectors \(e_i\) in the three-dimensional affine plane \(\sum_i x_i=1\) in Euclidean four-space. Its centroid is \(c=(1/4,1/4,1/4,1/4)\). Normalize its volume to one. For \(z\in P\), define \(n_i=\max(-z_i,0)\) and \(d=\sum_i n_i\). The convex hull \(Q\) of the tetrahedron and \(z\) consists of the original tetrahedron and the pyramids from \(z\) to its visible faces. These pyramids have disjoint interiors, with respective volumes \(n_i\). Consequently \(d\le E\), and the entire polyhedron lies in \(H=T+E(T-T)\). Indeed a barycentric vector with total negative part \(d\) can be written as the difference of positive combinations of total masses \(1+d\) and \(d\).

The centroid of pyramid \(i\) has barycentric vector \((z+\mathbf 1-e_i)/4\). Thus the centroid \(g_Q\) satisfies

\[
4(1+d)(g_Q-c)=dz-n .
\]

For \(g\) the centroid of \(P\), we can therefore write \(g=(1-\beta)g_Q+\beta b\) with \(b\in H\) and \(\beta=(E-d)/(1+E)\). This follows by integrating the remaining volume. If \(E\) is an upper bound on the actual excess, the same representation holds by taking \(b\) to be a convex combination of the remainder centroid and \(g_Q\). Both are in \(H\). This coupling matters because a point far outside the tetrahedron already accounts for a definite portion of the available volume.

## A separating section at each corner

Write \(v=e_i\) and \(s=(1-E)/2\). Consider the section \(z_i=1-s\) and the cap \(z_i>1-s\). Two cap interiors cannot overlap inside \(P\), since two such coordinates would have sum greater than \(1+E\). We bound the squared-distance difference \(\Delta=|z-g|^2-|v-g|^2\) for all points in the section.

Put \(y=z-v\). Using the preceding centroid formula, an upper bound for \(\Delta\) is

\[
|z|^2-1-\frac{y\cdot(dz-n)}{2(1+E)}
+\frac{2(E-d)}{1+E}\left[(1+E)\max_k(-y_k)+E\max_k y_k\right].
\]

To verify the last term, maximize \(-y\cdot b\) over \(H\), observing that \(y\cdot c=0\). For fixed \(d\) and a fixed set of negative coordinates the bound is convex in \(z\). Indeed \(y\cdot z=|z|^2-(1-s)\) and \(y\cdot n=-\sum_{z_k<0}z_k^2\). The quadratic coefficients are \(1-d/[2(1+E)]\) on the nonnegative coordinates and \(1-(1+d)/[2(1+E)]\) on the negative coordinates. Both are positive. The remaining maxima are convex. The positive coordinates other than \(i\) have sum \(s+d\), and the negative parts have sum \(d\). It thus suffices to check vertices of this product of simplices, of the form

\[
z=(1-s)v+(s+d)e_j-de_k,\qquad j,k\ne i,\quad j\ne k.
\]

Write \(h=-2s+2s^2+2sd+2d^2\). After multiplying by \(2(1+E)\), the bound is

\[
N(d)=2(1+E)h-d(h+s)-d^2+
4(E-d)\big[(1+E)\max(s,d)+E(s+d)\big].
\]

For \(0\le E\le(\sqrt{10}-2)/3<2/5\), its maximum on \(0\le d\le E\) occurs at \(E\). On \(d\le s\) its derivative is the concave quadratic

\[
(11E^2-3E)/2+(2E+4)d-6d^2.
\]

If \(E\le s\), this derivative at \(E\) is \(E(3E+5)/2\). By concavity, the maximum of \(N\) is at one of the two interval endpoints. The last endpoint exceeds or equals the first by \(E^2(9E+1)/2\). If \(E>s\), then \(E>1/3\), and the derivative is positive at 0 and at \(s\), where it equals \((6E^2+E+1)/2\). On \(s\le d\le E\) the derivative is

\[
(15E^2+5E+4)/2-(6E+4)d-6d^2 .
\]

It is decreasing and at \(E\) equals \((4-3E-9E^2)/2>0\). Substituting \(d=E\) now gives

\[
\Delta\le (3E^2+4E-2)/4.
\]

For \(E<(\sqrt{10}-2)/3\) this is strictly negative. In each closed cap of \(P\), the original tetrahedron vertex beats every point of the cutting section. A maximizer therefore lies strictly inside the cap halfspace and is a local maximum of squared distance on \(P\). Such a point is a vertex by strict convexity of squared distance. Its derivative along each incident edge is strictly negative, since even a zero initial derivative gives strict quadratic increase. The four disjoint cap interiors give the four claimed unstable corners.

## Allowing affine distortion

Pull \(P\) back to the regular coordinates by the inverse affine map. Its uniform centroid pulls back with it. In these coordinates each barycentric coordinate of the centroid lies between \((1-E)/4\) and \((1+E)/4\), by the inscribed-simplex centroid inequality. Maximizing \(|v-g|^2\) on this box with coordinate sum one gives \((3+2E+E^2)/4\). Its extreme points have two upper and two lower coordinates when \(E>0\). [Centroid inequality and proof](ten-percent-centroid.md)

Scale the physical map \(A\) to have smallest singular value one. Its squared-distance difference is bounded by \(K^2\Delta+(K^2-1)|v-g|^2\), which is strictly negative under the stated inequality. This inequality already requires \(3E^2+4E-2<0\), since \(K\ge1\). The four cap maxima persist in the physical metric.

## A sharp two-corner bound for every tetrahedron

There is also a shape-independent margin for the original tetrahedron. For at least two of its vertices \(v\), every other vertex \(w\) satisfies

\[
(v-c)\cdot(v-w)>\tfrac14 |v-w|^2 .
\]

To prove this, draw an arrow from \(v\) to a vertex violating the strict inequality whenever one exists. Each arrow strictly increases squared distance from \(c\), by at least half the squared edge length. If at most one vertex satisfies all inequalities, the arrows therefore produce a tree directed toward a single root. The following table lists all rooted tree types, after relabeling the root 0. For the three displayed parent arrows from vertices 1, 2, 3, multiply \(4(v-c)\cdot(v-w)-|v-w|^2\) by the indicated weights and add.

| Parents | Weights | Diagonal entries of the resulting matrix | Upper off-diagonal entries in order 12, 13, 23 |
|---|---|---|---|
| 0, 0, 0 | 1, 1, 1 | 2, 6, 6 | 3, 3, 3 |
| 0, 0, 1 | 2, 1, 3 | 6, 18, 12 | 10, 8, 12 |
| 0, 1, 1 | 1, 1, 1 | 2, 6, 6 | 3, 3, 3 |
| 0, 1, 2 | 1, 2, 1 | 2, 4, 10 | 2, 4, 2 |

For each Cartesian coordinate the matrix is in the first three centered vertex coordinates, with the fourth equal to minus their sum. All four matrices are nonzero and positive semidefinite, as their principal minors verify. A full-dimensional tetrahedron spans all three coordinate directions in this representation, so the total weighted sum is strictly positive. This contradicts the nonpositive sum on violating arrows. The factor \(1/4\) cannot be increased uniformly: take an equilateral triangle of circumradius \(r\) with an apex one unit above its center. At each base corner the ratio of the two sides, before the factor \(1/4\), for the edge to the apex is \((r^2+1/4)/(r^2+1)\), tending to \(1/4\).

## Check on the seventeen-edge atlas

Using the published integer-coordinate realization for each of the 555 layouts remaining after layout 502, we selected a maximum-volume tetrahedron among the 210 quadruples of corners, breaking ties lexicographically. In **548 of the 555**, that tetrahedron exceeds the regular-case mass threshold. For each of those 548, we applied the affine map making it regular and independently counted strictly unstable corners by rational edge comparisons. There were 304 examples with four, 195 with five, 46 with six, and three with seven. These are particular affine realizations. The theorem also applies to all other shapes satisfying its mass and distortion bounds. No whole layout is removed from the census by this count. [Construction of the atlas examples](affine-peak-atlas.md) · [Layout 502 exclusion](layout-502-complete.md)

The [standalone verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/tetrahedral-mass-peaks.zip) contains the input, both checks and this note. After extraction run the following commands with Python's standard library.

~~~sh
python -B -S check_tetra_cap_algebra.py
python -B -S check_tetra_mass_orbits.py
~~~
