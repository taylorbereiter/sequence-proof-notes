# A limit on redistributing the center of the 276-edge specimen

Research directed by Taylor Bereiter, with mathematical development and computation by OpenAI Codex. December 3, 2026. Computational preprint awaiting external review. The specimen descends from Tancredi Schettini Gherardini's construction. A documented positive affine density puts its balance center at \(p\) and gives exactly one stable and one unstable equilibrium there. Write \(g\) for the original uniform centroid.

**Scope.** Move a set of pairwise nonadjacent original corners. Keep the same face incidences, keep every original face of four or more sides in its own supporting plane, and preserve the volume separately in the displacement of each chosen corner. Here individual volume preservation means that its signed volume change, holding all other vertices in their original positions, is zero. The upper bounds below allow the distances moved to be arbitrarily large subject to these geometric requirements. For every resulting convex solid the new uniform centroid \(g'\) satisfies

\[
\lVert p-g'\rVert >0.43984\lVert p-g\rVert.
\]

If every pair of moved corners has graph distance at least three, the constant improves to \(0.52861\). These conclusions concern the given point \(p\). Another point may have the desired balance properties on a deformed solid.

**Proof.** Use an oriented triangulation of the boundary. Each triangular facet uses its actual three corners. On a larger facet triangulate the boundary edges radially from a fixed point of its original plane. Signed area integration continues to work if that point later lies outside the polygon. Because simultaneous movers are never adjacent, no resulting oriented triangle contains two moving corners.

For the triangles containing vertex \(v\), write their cyclic order as \((v,a,b)\), let \(D=\sum a\times b\), and put \(B=6\operatorname{vol}(P)\). For an individual displacement \(d\), the change in six times the volume is \(D\cdot d\). Volume preservation requires \(D\cdot d=0\). In this subspace the moment change is exactly linear, at every displacement size. For a test direction \(u\) the corner contributes

\[
4B\,u\cdot\Delta g_v=(v\cdot D)(u\cdot d)+\sum_{a,b}\big[u\cdot(a+b)\big]\big[(a\times b)\cdot d\big].
\]

This follows by subtracting the old tetrahedral first moments from the new ones. The only quadratic term is \((D\cdot d)(u\cdot d)\), which vanishes. The contributions add exactly. Preserving an incident polygonal wall with normal \(q\) also requires \(q\cdot d=0\). Applying all such equalities leaves 115 of the 151 vertices fixed, 35 with one permitted direction, and one with two.

For the remaining unknown displacements the checker includes the halfspaces of the fixed nonincident polygonal walls. A triangular wall is also fixed whenever its only movable vertices are neighbors of the vertex currently being moved. With graph separation at least three, every triangular wall containing a neighbor also stays fixed. Each such wall supplies a linear upper bound on its normal's projection of \(d\). In the remaining at-most-two-dimensional parameter space, nonnegative rational combinations of one or two wall inequalities bound the contribution along \(u=(659526,1605295,-392428)\). Taking the largest total over compatible subsets is a finite maximum-weight independent-set calculation using integer weights.

Write \(s=u\cdot(p-g)>0\). The resulting upper bound on \(u\cdot(g'-g)/s\) is less than \(0.23659\) for nonadjacent corners, or \(0.08251\) at graph separation at least three. Applying Cauchy–Schwarz to \(p-g'\) gives the stated Euclidean bounds. The checker certifies the rational comparisons exactly.

The complete replay checks the same upper bounds using a second choice of fixed points in the large face planes. It independently differences the exact first moments of each allowed corner displacement. The two target centers and the original volume agree in two different exact interior tetrahedral decompositions. The starting body has 50 stable, 114 saddle and 66 unstable equilibria at uniform density. Its positive affine density changes these counts to one stable, no saddles and one unstable.

## Two smaller comparison bodies

The archive includes integer supporting-plane coordinates for two outward hull edits of 278-edge constructions. The edit of the compressed parent has 68 corners, 151 edges and 85 faces. The edit of the original parent has 94 corners, 231 edges and 139 faces. Both have two stable faces, two saddle edges and two unstable corners at uniform density. These examples show what the construction achieved. The verified construction upper bound for one stable and one unstable equilibrium remains 278 edges.

## Sources and reproduction

Run `python -B -S replay.py` after extracting the archive. Python 3.11 or later suffices for the theorem. To also reconstruct every equilibrium in the two smaller bodies and in the weighted and uniform 276-edge specimen with two original verifiers, run `python -B replay.py --examples` with NumPy and SciPy. The included README lists the exact input hashes.

The archive preserves Tancredi Schettini Gherardini’s upstream attribution and license. Taylor Bereiter directed the investigation. OpenAI Codex developed the movement argument and the exact computation. [Movement certificate and comparison bodies](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-centroid-movement.zip). [Previously released geometry and affine density](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-affine-density.zip). [Construction history and source](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/construction-history.md).
