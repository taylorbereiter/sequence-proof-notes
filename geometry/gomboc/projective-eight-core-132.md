# Every perspective of an open family in layout 132 has at least two unstable corners

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Theorem.** There is a nonempty open set in the projective shape space of seventeen-edge layout 132 such that **every bounded projective image** of every member has at least two strictly unstable corners about its own uniform volume centroid. This includes every invertible affine deformation and all physical Euclidean metrics. We give an explicit four-parameter family of pairwise projectively distinct labeled solids in the excluded set. Layout 132 remains open away from the proved region. [Eight-coordinate projective atlas](projective-corner-frame.md) · [Exact construction and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-projective-eight-core-132.zip)

The underlying observation is that a perspective can enlarge a small tetrahedral corner. For these solids it cannot enlarge enough of the four specified corners at once. Whichever perspective is chosen, two corners can be removed with such a small combined loss of material that the remaining eight-vertex hull contradicts a necessary equilibrium condition. The pair allowed to stay small can change with the perspective.

## A test for all perspectives

Let a ten-vertex convex polyhedron have four marked, mutually nonadjacent simple corners $a_1,\ldots,a_4$. A simple corner has three edge neighbors. These neighbors span its base triangle $S_i$, and deleting the corner removes exactly the tetrahedron on $S_i$ with apex $a_i$. Choose any vertex $w_i$ strictly on the other side of the base. Let $r_i>0$ be the volume of the corner tetrahedron divided by the volume of the comparison tetrahedron with base $S_i$ and apex $w_i$.

Write $s_f(x)\ge0$ for an inward affine slack of each physical facet. Its positive scale is arbitrary. Fix

$$\delta=(1/22500)^3=\frac1{11390625000000}.$$

Suppose that for every subset $J$ of three of the four marked tips and every facet $f$ one has

$$
\sum_{i\in J}s_f(a_i)>\frac{2}{\delta}\sum_{i\in J}r_i\,s_f(w_i).
\tag{1}
$$

Normalize the denominator $\ell$ of a bounded projectivity to have positive sign on the original polytope. Every such affine $\ell$ is a nonnegative combination of the facet slacks. To see this, translate an interior point to zero and normalize $\ell(0)=1$. Then $\ell=1-u\cdot x$ for $u$ in the polar polytope. Express $u$ as a convex combination of its vertices, the normalized facet normals. The same weights express $\ell$ as a combination of the corresponding normalized slacks.

Consequently (1) also holds with $s_f$ replaced by $\ell$. In each triple $J$ at least one index satisfies $\ell(a_i)>2r_i\ell(w_i)/\delta$. At least two indices among all four satisfy it, since otherwise a triple could avoid every good index. For a projectivity given by homogeneous matrix $H$, the absolute volume of a tetrahedron transforms by the factor $|\det H|/\prod_j\ell(v_j)$ over its four corners. The two tetrahedra with base $S_i$ therefore have transformed volume ratio

$$r_i\frac{\ell(w_i)}{\ell(a_i)}<\frac{\delta}{2}$$

for each of those two indices. Each comparison tetrahedron lies inside the transformed body, so each selected corner tetrahedron occupies less than $\delta/2$ of the whole volume.

Delete those two corners. Deleting the first cut tetrahedron preserves the second simple corner and its three original neighbors because the two tips are nonadjacent. The first tetrahedron does not meet a neighborhood of the other apex, and the other three original edges retain their endpoints. Thus the volume removed in both deletions is the sum of the two ear volumes, with disjoint interiors. The retained eight-vertex hull in our example is full dimensional. The omitted volume fraction is strictly below $\delta$.

The previously certified radial bound applies to **every** full-dimensional inscribed subpolyhedron with at most eight vertices in a homogeneous convex solid with just one strictly unstable corner. Its omitted volume fraction must exceed $(1/(9\cdot2500))^3=\delta$. It makes no assumption about connectivity of the eight retained vertices in an ascent tree, and it applies after the uniform centroid is recomputed in the transformed body. This proves the exclusion. [Prior volume theorem, section “A volume bound without connectivity”](small-core-peak-margins.md)

## Four small ears in layout 132

Use the integer reference realization of layout 132. In the original order $0,\ldots,9$ its coordinates are

$$
\begin{gathered}
(0,0,479),\ (0,780,0),\ (428,44,165),\ (504,132,60),\ (632,116,4),\\
(674,62,15),\ (605,95,30),\ (637,91,16),\ (479,257,0),\ (780,0,0).
\end{gathered}
$$

Keep vertices $0,3,6,7,8,9$ fixed. For each row of the table replace the indicated corner $x_i$ by $(1-t_i)y_i+t_i x_i$, where the four factors vary **independently** over $0<t_i\le10^{-15}$. Each target $y_i$ lies in that corner's base triangle. Its determinant height above the base is therefore multiplied by $t_i$, while the comparison tetrahedron stays fixed.

| Tip | Three base labels | Target $y_i$ | Comparison vertex $w_i$ | Exact volume ratio $r_i$ |
|---:|---|---|---:|---:|
| 1 | 0, 8, 9 | $(x_0+x_8)/2$ | 3 | $(479/85)t_1$ |
| 2 | 0, 3, 9 | $x_3$ | 8 | $(44/85)t_2$ |
| 4 | 7, 8, 9 | $x_7$ | 0 | $(4/409)t_4$ |
| 5 | 6, 7, 9 | $x_9$ | 0 | $(1/227)t_5$ |

The checker verifies the exact labeled face lattice of the positive family. Every oriented four-point determinant is affine separately in the four parameters. For every cyclic triple of every listed face and each outside corner it verifies the required weak side throughout the 16 vertices of the closed parameter box and the strict sign at its all-positive vertex. Each point with all four parameters positive gives this latter vertex positive weight in the multilinear interpolation. The face coplanarities hold throughout. At the all-positive point the checker also constructs the hull independently from its supporting triples. The signed comparisons establish the original strictly convex face cycle and outside support throughout the positive box.

For (1), use the original fixed support plane for every nontriangular facet; every marked tip incident to such a facet moves toward a point on that plane. Each triangular facet contains exactly one moving tip, so its defining determinant plane is affine in that factor. Its slack on other vertices is separately affine in their factors, and its slack on its own tip is identically zero. Write $r_i=t_i r_i^0$. For each of the 36 pairs $(J,f)$, the checker takes the minimum of $\sum_{i\in J}s_f(a_i)$ and the maximum of $\sum_{i\in J} r_i^0s_f(w_i)$ over the 16 box vertices. These minima and maxima bound the full box by separate affinity. Even after multiplying the upper bound by $2\cdot10^{-15}/\delta$, the lower bound is strictly larger. Over the pairs with positive upper bound, the least ratio of these certified bounds is

$$\frac{370826666666666497120000}{108831195000001181778741}>3.4.$$

This proves (1) simultaneously over the whole parameter family using integer and rational arithmetic.

## How much of shape space is covered?

The five unchanged corners $0,3,6,7,9$ form a projective frame. The five signed four-corner determinants in their lexicographic order are $-66300,137280,377520,177060,3120$. None vanishes. A projectivity carrying one labeled family member to another must fix this frame pointwise and is therefore the identity. The positions of the marked tips then determine all four factors. In particular these parameters represent genuine variations of projective shape.

At any point with positive parameters the face incidences persist locally within layout 132, and all 36 inequalities have strict margins. Facet slacks may be chosen continuously from noncollinear triples of the true faces with a fixed inward sign. All four volume ratios are continuous there and their denominators remain positive. Thus the exclusion contains an open neighborhood of every displayed member within the layout's realization space. Its saturation under projectivities is open and gives a nonempty open set in the eight-coordinate projective atlas. We do not estimate its fraction of that space. The presence of an open excluded set does not settle all realizations of layout 132.

Extract the archive and run **python -B -S replay.py**. Add **--full** to verify the stored input atlas and the prior small-core radial certificates as well. [Download the proof and standard-library replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-projective-eight-core-132.zip)
