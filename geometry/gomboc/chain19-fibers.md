# Moving one end corner through its full range on 172 seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Result.** Start with any of the 172 published integer-coordinate solids for the seven-tetrahedron chain. Keep nine corners fixed and move its remaining end corner by changing the last cell-volume ratio in the published coordinates. Throughout the entire range that preserves the original seventeen-edge layout, the uniform solid has **at least two strictly unstable corners or at least two strictly stable faces**. Its actual volume centroid is recalculated at every position. Fourteen of the ranges extend to arbitrarily large ratios. [Standalone proof and data](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain19-fibers.zip)

Each starting example already passes the earlier largest-tetrahedron and largest-three-edge-corner volume tests. The result rules out a continuous one-parameter repair on each example. Other coordinates and affine changes of the physical metric remain open. No entire combinatorial layout is excluded, and the minimum edge count remains open. [Starting solids](chain19-geometry.md) · [Reconstruction coordinates](chain19-coordinates.md)

## Which motion is tested

In the chain labels, the last cell \((0,2,4,8)\) attaches across the triangle \((2,4,8)\) to \((2,4,8,9)\). The parameter \(t\) is the volume of the last cell divided by that of its neighbor. We fix the initial tetrahedron in the physical coordinates of the published specimen, the first five cell ratios, and the five free shape coefficients. The reference metric is the ordinary Euclidean metric of those coordinates.

All vertices other than \(x_0\) are then constant. The attachment formula makes \(x_0(t)\) affine in \(t\). The independently written checker recovers its velocity directly. It imposes unit rate of increase in the oriented last-cell ratio, imposes zero normal velocity in each fixed incident polygon plane, and preserves the required free coordinates on the attaching triangle. These give three independent scalar equations. The checker solves them with rational arithmetic, returns to the supplied integer shape at the original ratio, and re-encodes the coordinates on both sides of that ratio.

Every oriented volume of a triangle from a listed face and a vertex outside that face is affine in \(t\), since only one vertex moves. A true convex realization requires every such volume to keep its original strict sign. Those signs enforce the supporting plane and cyclic order of each strictly convex face. Orientations are fixed across physical faces by their common edges and the fixed three-dimensional portion of the polyhedron. The required face coplanarities hold identically. Intersecting the strict linear inequalities with \(t>0\) gives one open interval with rational finite endpoints, or a half-line. At a finite endpoint a cell or an original strict face condition degenerates. The theorem addresses genuine realizations in the open interval.

## Proving the equilibrium counts between sampled positions

The total volume is affine in \(t\), and the first volume moment has degree at most two. Both follow from the tetrahedral volume and centroid formulas. Write the moving centroid as \(g(t)=G(t)/W(t)\), with \(W(t)>0\). A vertex \(x_i\) is strictly unstable if every incident edge has negative initial squared-distance derivative, equivalently

\[
 (g(t)-x_i(t))\cdot(x_j(t)-x_i(t))>0
\]

for each neighbor \(x_j\). A face is strictly stable if the orthogonal projection of \(g(t)\) onto its plane lies strictly inside the face. Testing the projected point against each polygon edge also gives strict polynomial inequalities after clearing positive denominators.

The first checker integrates the seven chain cells and proves the necessary signs in a Bernstein basis. Nonnegative Bernstein coefficients with at least one positive coefficient give strict positivity throughout the open interval under test. Where those signs do not already certify two features of the same type, it bisects the interval and separately proves the signs at the dividing point. An unbounded interval is parameterized by \(t=L+x/(1-x)\), \(0<x<1\), with \(L\) its lower endpoint.

The independent checker integrates a different tetrahedral subdivision, obtained by triangulating the physical boundary and coning its polygons from vertex 3. For an alleged unstable corner it tests **every other vertex**. For a stable face it computes the support-plane projection of the true centroid and compares it to **every other physical supporting plane**. It uses a Sturm sequence for each resulting polynomial, checks positivity at an interior rational point, and verifies that there is no real zero anywhere inside that interval. One-sided signs handle zeros at interval endpoints. Every interior splitting point is checked separately with exact arithmetic.

The replay covers 223 open subintervals and all 51 internal splitting points, with 3,946 interval polynomial tests in the second checker. An unstable pair alone supplied all the certificates on 138 paths. A stable pair supplied them on 18, and 16 paths used both types. These numbers describe the proof witnesses. A body may have additional equilibria.

Extract the archive and run:

~~~console
python -B -S chain19_fiber_recheck.py witnesses.json chain19_fiber_all.json
~~~

To regenerate the Bernstein certificate as well, run:

~~~console
python -B -S chain19_fiber.py gomboc-chain19-geometry.zip --out regenerated.json
python -B -S chain19_fiber_recheck.py witnesses.json regenerated.json
~~~

The archive includes the previously frozen geometry and coordinate packages. The independent checker pins the exact input witness bytes by SHA-256. Both checkers use only the Python standard library.
