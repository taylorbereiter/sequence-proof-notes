# All-perspective exclusion regions in 202 seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Theorem.** In 202 of the 549 remaining ten-vertex layouts, there is a nonempty open set of projective shapes whose every bounded projective image has at least two strictly unstable corners about its own uniform volume centroid. For each of the 202 we give explicit independent intervals for three or four parameters and prove the result throughout their Cartesian product. The initial parameters need only be positive, however close to zero. These are exclusions within the layouts. The 202 include the previously studied layout 132. [Original four-ear argument](projective-eight-core-132.md) · [All 202 constructions, interval certificates and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-projective-ear-boxes-202.zip)

Each construction starts from the published integer realization of its layout. Choose $k$ mutually nonadjacent simple corners, where $k=3$ or $4$. Replace each tip $a_i$ by $(1-t_i)y_i+t_i a_i$, where $y_i$ is the barycenter of a recorded nonempty subset of its three base vertices. All unmarked vertices remain fixed. The following upper endpoints were directly verified. Every choice of the positive factors up to the stated endpoint is covered.

| Number of independent factors | $0<t_i\le10^{-15}$ | $0<t_i\le10^{-16}$ | Layouts |
|---|---:|---:|---:|
| Three | 143 | 23 | 166 |
| Four | 35 | 1 | 36 |
| **Total** | **178** | **24** | **202** |

The boxes describe small corners close to their base triangles. Five of the unchanged vertices are in projective general position in each construction. A projectivity fixing five such points is the identity. Consequently different parameter values in a displayed box give different **labeled projective classes**. In addition, the inequalities proving each exclusion persist on an open neighborhood in the eight-dimensional intrinsic shape space at every member of these boxes. The proof gives no estimate for the proportion of this space they occupy. [Input atlas](chain-chart-atlas.md) · [Projective shape coordinates](projective-corner-frame.md)

## Why a perspective cannot enlarge enough corners

Cutting a simple corner off its three neighbors removes a tetrahedron, called its ear. If two tips are nonadjacent, deleting one leaves the other tip and its three original edges intact, so the volumes of their cuts add. A uniform body with only one strictly unstable corner must leave a volume fraction strictly greater than $\delta=1/22500^3$ outside any full-dimensional inscribed polyhedron with at most eight vertices. It therefore suffices to prove that in every projective chart at least two of the marked ears each occupy at most $\delta/2$ of the whole volume. Which two are small can depend on the chart. [Unconditional eight-vertex volume bound](small-core-peak-margins.md)

For each subset $J$ of $k-1$ marked tips, choose for each $i\in J$ an unmarked comparison vertex $w_{J,i}$ strictly on the opposite side of its base triangle. **The comparison vertex may depend on $J$.** Both tetrahedra have the same base, so their original volume ratio is $t_i r^0_{J,i}$, where $r^0_{J,i}$ is the ratio before any tip is moved. This follows from the affine dependence of signed height and from the target $y_i$ lying in the base plane.

For each true facet $f$, let $s_f$ be an affine defining function, zero on the plane and positive inside the solid. Verify

$$
\sum_{i\in J}s_f(a_i(t_i))
 \ \ge\ \frac{2}{\delta}\sum_{i\in J}t_i r^0_{J,i}\,s_f(w_{J,i}).
$$

A bounded projectivity has an affine denominator $\ell$ of positive sign throughout the polytope after choosing its sign. Every such affine function is a nonnegative combination of the facet slacks. Indeed, normalizing its value at an interior origin gives $1-u\cdot x$ with $u$ in the polar polytope, and its vertices are the normalized facet normals. Thus the same inequality holds for $\ell$.

At least one $i$ in each $J$ satisfies $\ell(a_i(t_i))\ge (2/\delta)t_i r^0_{J,i}\ell(w_{J,i})$. The transformed volume of a tetrahedron on four corners is proportional to its original volume divided by the product of their four denominator values, with the same proportionality factor throughout the solid. The shared base cancels, so the transformed ear's fraction of its comparison tetrahedron is at most $\delta/2$. It is then at most this fraction of the whole solid. Each $J$ contains at least one small ear. If fewer than two of the $k$ ears were small, a subset of $k-1$ would miss them all. Removing two small ears leaves the forbidden eight-vertex hull. The checker verifies that the unchanged core already contains a nonflat tetrahedron.

## Exact verification throughout each interval

First the checker recovers the simple tips and their three neighbors from the physical face cycles. It verifies nonadjacency, the support and convex order of each physical face, and the signed tetrahedron volume identities. A four-point determinant is affine separately in each moving parameter, since each parameter moves just one listed corner. Every required weak support sign at the vertices of the closed box therefore holds throughout. The determinant sign is strict at the corner with all parameters at their upper endpoint. Every point with all parameters positive assigns that corner positive multilinear interpolation weight, giving the required strict support throughout the physical box. Coplanarities hold at the box vertices and hence throughout it. Independently at the all-positive corner the checker reconstructs the entire hull from all supporting triples and measures the actual ear/comparison volumes.

On a nontriangular facet the original supporting plane stays fixed because every moving tip belonging to it moves toward points in the same plane. A triangular face contains at most one moving tip, since the marked corners are pairwise nonadjacent. Its defining coefficients are therefore affine in at most one parameter $t_j$. Its value on that tip is identically zero. Its values on unmarked comparison corners are affine in $t_j$.

It follows that the difference between the two sides of the displayed inequality has degree at most one in each parameter except that it can have degree two in $t_j$ through the term $t_j s_f(w_{J,j})$. Fix all the other parameters at interval endpoints. If $q$ is this quadratic on the interval $[0,U]$, its Bernstein coefficients are

$$
q(0),\qquad 2q(U/2)-\tfrac12\bigl(q(0)+q(U)\bigr),\qquad q(U).
$$

Their nonnegativity proves $q\ge0$ throughout the interval; multilinear interpolation in the other parameters completes the proof on the box. The checker uses exact integers after a common denominator scaling. Across the 202 layouts it verifies **5,778 facet/subset inequalities** by **70,052 Bernstein coefficient sign tests**. Of the facet/subset inequalities, 152 vanish identically because every tip and every selected comparison in the sum lies on that facet. These equalities are preserved by the marked face incidences. All other inequalities are strict in the positive box by the positive weight of the all-upper box corner.

This also proves openness beyond the explicit boxes. At a fixed member, the strict inequalities persist under small realization changes, using continuously chosen inward supporting planes and the actual ear/comparator volume ratios. The structural zeros persist under the same marked incidences. The resulting excluded region is open after passage to projective shape space.

## Size and scope of the exclusion

For each of the 202 layouts, the original integer reference solid supplies a concrete class outside the all-chart concentration region proved here. In its original chart, deleting any two corners gives a proper subpolytope. Both six-times-volumes are integers, since a polytope with integer vertices can be triangulated at its own vertices. The omitted fraction is therefore at least the reciprocal of the original six-times-volume. The largest of these 202 six-times-volumes is 123,391,475 on layout 607, giving a uniform lower bound $1/123391475>1/22500^3$. Thus the original chart lacks the pair of exceptionally small ears asserted for every chart of the excluded families. Whether those reference solids or other realizations are excluded by different equilibrium arguments is a separate question. The whole-layout count is unchanged.

Extract the archive and run **python -B -S replay.py**. The file **candidate-pairs.json** gives all original layout identifiers, ordered tips, base triangles, collapse targets, and comparison choices in lexicographic subset order. **verified-boxes.json** gives each layout's interval endpoint, number of independent factors, exact sign-check counts, and a fixed projective frame. Add **--full** to replay the original layout-132 theorem and its atlas and radial-margin prerequisites. [Download the proof and standard-library checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-projective-ear-boxes-202.zip)
