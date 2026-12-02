# All 549 reference solids fail throughout their affine classes

Research directed by Taylor Bereiter. Mathematical development and exact computations by OpenAI Codex. Google Antigravity independently checked the argument for listing ray intersections in lower-dimensional cases. December 3, 2026. External mathematical review is pending.

None of the 549 rational, uniform-density, seventeen-edge reference solids can acquire just one stable and one unstable equilibrium under an invertible affine transformation. The exclusion also holds under sufficiently small changes to the reference coordinates preserving the face layout, followed by any affine transformation. The size of each such neighborhood is unspecified. Larger relative movements of the corners can produce a candidate elsewhere in the same layout. The minimum-edge interval remains **17 through 278**. [Quarter-volume benchmark and input coordinates](quarter-volume-benchmarks.md) · [Earlier common-metric contact test](joint-benchmark-contacts.md)

| Cumulative necessary tests | Labeled assignments remaining | Reference affine classes remaining |
|---|---:|---:|
| Previous contact, census and volume tests | 266 | 90 |
| Opposite endpoint for each of the two tree roots | 109 | 44 |
| Opposite points spanned by at most three vertices at those roots | 3 | 2 |
| Same test at every intermediate vertex with descendants | 1 | 1 |
| Positive metric identity on the last assignment | 0 | 0 |

An assignment specifies the physical tree, its unstable corner, and the stable face that roots the complementary polar tree. The previous benchmark checks included every symmetry-equivalent labeling of each solid. The included program reconstructs all 266 starting assignments before applying the new tests. A sufficiently small generic affine perturbation within an affine class preserves nondegenerate equilibrium counts. The complementary ascent-tree prerequisite therefore also covers incidental slope ties in a candidate. [Complementary trees and the affine perturbation argument](joint-benchmark-contacts.md)

## Opposite rays through small subsets

Place the true volume centroid at zero. If the tree points toward its root, each child vector \(x\) and its parent \(p\) satisfy \(x\cdot(p-x)\ge0\) in the deformed Euclidean geometry. The same inequalities hold on the polar tree about this origin. An intermediate vertex can serve as a root for the descendants below it. No centering of the polar by its own centroid is involved.

Let \(r\) be such a root. If the convex hull of selected descendants contains \(-kr\) for \(k>0\), this point survives every invertible linear change of coordinates with the same coefficient \(k\). Group the selected vertices by the first edge on their route from \(r\). Let \(m,n\) be the largest and second-largest group depths, with \(n=0\) for a single group. The sharp two-arm bound gives \(k\le C_{m,n}\), including when branches split farther along a route. The checker uses rational upper bounds on this coefficient. For depth one a positive opposite point is impossible. For depth two in one group, every selected point and the root have positive dot product with the first child. For depth two in multiple groups the root projection gives \(k\le1/8\). [Sharp two-arm theorem](sharp-two-arm-ray.md) · [Rational coefficient checker](check_double_width.py)

The list of ray intersections can be computed once from the coordinates and used with every rooting. Enumerate affinely independent tetrahedra and compute the barycentric weights of zero. If the weights are nonnegative and the weight at \(r\) is \(0<w<1\), the positive weights at the remaining vertices express \(-[w/(1-w)]r\) as their convex combination. Record just those vertices. The root may be tested against this support whenever all its members are descendants.

This enumeration includes the farthest point on the opposite ray attainable in the hull of *any* subset. Maximize \(w\) among all barycentric representations of zero using the root and that subset. A maximizing extreme representation has affinely independent positive support. Otherwise an affine dependence permits two opposite perturbations of its positive weights. The support can be extended to four affinely independent vertices of the full solid, with zeros at the extra vertices. This covers intersections supported on a single vertex or on an edge. As a separate check on every benchmark entering this stage, the extreme coefficient for each physical and polar root is recovered independently from the supporting planes.

## The last assignment has two contradictions

Layout 17, physical tree mask 92850, unstable vertex 4 and resting face 5 is the last labeled assignment. In one proof use the ten physical vectors \(x_i\) and their positive definite metric \(M\). Each of the three tree edges \(6\to7,5\to6,2\to5\) gives a nonnegative form \(x_i^T M(x_j-x_i)\). The squared radius at the unique unstable corner 4 is at least that at corner 8, since every corner reaching it along uphill edges has nondecreasing radius. The squared distances of the pairs \((1,9),(3,5),(5,8)\) are strictly positive. There is a strictly positive rational combination of these seven forms which is identically zero in all six entries of the symmetric matrix. This is impossible for a positive definite metric.

A second proof uses only the polar tree. Its four inequalities come from \(0\to3,1\to0,4\to1,7\to4\). Its three strictly positive squared distances use the pairs \((0,1),(0,5),(4,7)\). Again a positive rational combination of the seven forms is identically zero. The checker fixes the last weight to one, solves for the remaining six weights by exact elimination, and verifies positivity and every coefficient of the resulting identity. Either proof suffices. A separate implementation reconstructed both sets as seven symmetric outer-product matrices. It found rank six and a strictly positive null vector in both cases.

## Reproduction

The self-contained archive includes all three checkers, their data, and the four earlier input archives. Extract it and run `python -B -S check_benchmark_neighborhoods.py .` for the direct proof, `python -B -S check_benchmark_opposite_rays.py .` for the cumulative benchmark, or `python -B -S check_retained_face_fans.py .` for the separate retained-volume formulas. [Self-contained proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-all-549-affine-neighborhoods.zip)

Place the three pinned archives in one directory and run `python -B -S check_benchmark_opposite_rays.py /path/to/archives` with the companion scripts beside it. The program uses Python's standard library and verifies the archive hashes. The companion face-fan code supplies archive and face-edge helpers. [Main checker](check_benchmark_opposite_rays.py) · [Width bounds](check_double_width.py) · [Face-fan code](check_retained_face_fans.py) · [Contact archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/joint-benchmark-affine-contacts.zip) · [Census archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-path-joint-census.zip) · [Quarter-volume archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-quarter-volume-benchmarks.zip)

## An open neighborhood around every reference solid

A second run starts directly from the general seventeen-edge census. Thirty of the 549 reference layouts were already excluded for every possible geometry. On the remaining 519, the 74,694 assignments expand under the layout symmetries to **78,349 distinct labeled assignments**. The second run uses the coordinates, trees and relabelings from the pinned archives and applies no prior benchmark contact or volume exclusions.

The whole-body opposite extent is continuous in the vertex coordinates near a full-dimensional centered solid with the same faces. It is the reciprocal of a positive maximum of finitely many continuous vertex–plane scalar products. For the triangle test retain only tetrahedra in which all four barycentric weights are strictly positive. Their determinants stay nonzero, the weights stay positive, and each strict violation of the ray bound persists near the original coordinates. The volume centroid and polar vertices also vary continuously in this realization space.

These open ray tests exclude **78,340** labeled assignments. In each of the nine remaining assignments a seven-row metric identity with strictly positive weights gives a contradiction. In each identity the chosen six-row minor is invertible. Solving the linear system again at nearby coordinates varies the weights continuously and preserves their positivity. Each identity includes a squared distance between distinct vertices. The intersection of the finitely many open neighborhoods around a given reference solid is still a neighborhood. The exclusion is affine invariant throughout that set. The other realizations of each layout are a separate question.

Run `python -B -S check_benchmark_neighborhoods.py /path/to/archives` with the companion scripts and nine stored row selections. [Open-neighborhood checker](check_benchmark_neighborhoods.py) · [Nine exact row selections](benchmark-open-metric-relations.json)
