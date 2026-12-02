# A face path forces the unstable corner onto the resting face

Research directed by Taylor Bereiter. Proof development, computation and exact verification by OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Suppose a uniformly dense seventeen-edge polyhedron has a single nondegenerate stable face and a single nondegenerate unstable corner, and its canonical face tree runs from its resting face through every other face in sequence. Then its unstable corner lies on its resting face.** The preceding result already forced the corner tree to be a path through all ten corners. Its resting face is a pentagon or a hexagon. This proof eliminates all 60 remaining assignments with the unstable corner outside the resting hexagon. The peak lies at least three edges from either end of the corner path. Only the step counts (3,6) and (4,5) remain possible. The unstable corner meets exactly three or four true edges. [Complementary path theorem](paired-hamilton-paths.md) · [Starting census](polygon-path-census.md)

The marked tree pair uses the atlas's generic choice of the greatest radial slope at each corner. The restriction applies to layouts of nondegenerate solids through that choice. Independently picking a different tree at an exact slope tie would require its own analysis.

## Seven diagonals of a resting hexagon

Here is a geometric restriction that applies at every edge count. In a uniformly dense mono-monostatic nine-face polyhedron, suppose the resting face is a hexagon and just one polar wall points directly back to the resting wall. Let \(z\) be the perpendicular projection of the volume centroid onto the resting plane. **The perpendicular from \(z\) to the line of each of the three long diagonals lands strictly between the endpoints. This also holds for at least four of the six short diagonals. If two short diagonals fail, the two corners they skip are adjacent.** A long diagonal joins opposite vertices of the hexagon. A short diagonal skips a single corner. [One-return quadrilateral obstruction](nine-face-quadrilateral-returns.md) · [Earlier pentagon result](pentagonal-rest-endpoints.md)

Call the unique returning rim edge \(ab\). Its line has a strictly internal perpendicular from \(z\). Every other rim edge has an uphill direction, possibly with zero starting derivative, so the positive angular gap between its two endpoint rays seen from \(z\) is strictly less than \(\pi/2\). The returning edge spans an angle strictly below \(\pi\). A set of boundary vertices strictly surrounds \(z\) whenever every cyclic angular gap between them is less than \(\pi\).

The earlier one-return quadrilateral proof applies to **four retained vertices** that strictly surround \(z\), include \(a,b\), and have \(ab\) as their only edge with an internal perpendicular. The proof uses the four corner coordinates, the true returning wall's supporting inequality and its centroid bounds, and the global radius bound. The other three lines need not support the original solid. This same transfer already occurs in the proof for pentagon diagonals.

For a long diagonal, take the three-edge arc joining its endpoints that avoids \(ab\). Delete its two interior corners. If the erased angular span reaches \(\pi\), it lies below \(3\pi/2\), and the endpoint vectors based at \(z\) have negative inner product. Their joining line has an internal perpendicular. If the span is smaller than \(\pi\), the four retained corners strictly surround \(z\). Two sides are old uphill edges, one is \(ab\), and the fourth is the long diagonal. The quadrilateral obstruction forces an internal perpendicular on the diagonal.

Next delete two nonadjacent corners. Each erased arc has two edges and spans less than \(3\pi/2\), even if it includes \(ab\). If one erased span reaches \(\pi\), that skip already gives an internal perpendicular. Otherwise the four retained corners strictly surround \(z\). If \(ab\) remains, the quadrilateral obstruction forces an internal perpendicular on one of the two replacement diagonals. If \(ab\) was deleted, the two original sides are uphill. Every convex quadrilateral strictly enclosing \(z\) has a side with an interior nearest rim point. Thus one replacement diagonal has an internal perpendicular in this case as well. Any two exceptional skips must consequently be adjacent.

## Coupling the two perpendicular feet

Each of the nine face norms increases along a Hamiltonian face path. This orders the faces. The complete nine-face comparison census gives precisely the eight-arrow diagram 69 and the nine-arrow diagram 104 as possible superdiagrams of this path. In both, exactly one wall returns to the resting wall. The existing quantitative results put the planar distance \(d\) from \(z\) to \(ab\) strictly above \(4r/7\), where \(r\) is the stable-plane distance from the centroid. [Nine-face diagram census](stable-foot-weight-census.md) · [Distance in the two diagrams](pentagonal-rest-endpoints.md)

Let \(h\) be the nearest point of \(ab\) and let \(v\) be a farthest rim corner from \(z\), all as vectors based at the volume centroid. The rim divides at \(h,v\) into two uphill paths with \(j,k\) steps. If one step turns through angle \(\theta\), its planar radius grows by at least \(\sec\theta\). Concavity of \(\log\cos\), applied on the two paths separately, gives

\[
2\pi\le j\arccos(K^{-1/j})+k\arccos(K^{-1/k}), \qquad K=|v-z|/d .
\]

For \((j,k)=(1,5),(2,4),(3,3),(1,6),(2,5),(3,4)\) respectively, \(K^2\) is at least \(242,81,64,80,35,28\). The checker uses rational cosine bounds for four cases. For \(j=k=3\), equality uses \(\cos(\pi/3)=1/2\). For \((2,4)\) at \(K=9\), the angles \(A,B\) have cosines \(1/3,1/\sqrt3\), with \(\cos(2B)=-1/3\) and hence \(A+2B=\pi\).

Writing \(C\) for the relevant squared bound, the resulting linear Gram inequality is
\[
|v|^2-C|h|^2+(C-1)|z|^2\ge0.
\]
The point \(h\) has positive barycentric weights on \(a,b\), satisfies \(h\cdot a=h\cdot b=|h|^2\), and \(z\cdot a=|z|^2\). Throughout the resting polygon \(h\cdot x\le|h|^2\). On the adjacent wall across \(ab\) the reverse weak inequality holds. Indeed, if the functional were strictly smaller on the relative interiors of both adjoining faces, it would strictly support the solid along the edge and make \(h\) a saddle. The mono-monostatic hypothesis excludes this. The case of equality on the adjoining wall is covered.

The certificate combines the two endpoint-weighted Gram matrices with those for the face foot, physical volume partitions and centroid equations. Some proofs use the angular position in the rim cycle as well. The two corners nearest each endpoint along the respective boundary arc lie on that endpoint's side of the line through \(z,h\), since their angular span from \(h-z\) is below \(\pi\). Skipping the two nonadjacent internal corners numbered 1 and 3 in the chain from \(a=x_0\) to \(b\) leaves a polygon still strictly enclosing \(z\), so the corresponding face-barycentric weights can be set to zero. In the pentagon this retained polygon is the triangle \(x_0x_2x_4\). Where both sets of weights are multiplied, the products remain nonnegative and sum to their corresponding barycentric marginals. The stronger modes also use sums of exterior heights above a true facet and the global radius bound. [Centroid-height theorem](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/heptagonal-centroid-facet-width.zip) · [Seventeen-edge radius theorem](seventeen-edge-radius-20-5.md)

## Exact census

The starting ledger had 84,938 assignments, including 1,018 with the face path in question. Of those, 556 are excluded by the new certificates. The 462 remaining have the peak on the stable face. 526 original layouts still admit some assignment in the full census. The calculation checks 17,529 positive-definite integer matrices in both pivot orders. The largest rounding charge is 1,886 against a unit contradiction margin of \(10^{10}\). The unrestricted prize minimum remains open.

Extract the archive and run **python -B -S replay.py --workers 4**. It checks the numerical certificates using integer arithmetic, classifies the upstream face diagrams, verifies the univariate angular bounds and reproduces every change to the starting ledger. The reusable mask is in excluded.json.gz. [Archive and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-paired-rim-feet.zip)
