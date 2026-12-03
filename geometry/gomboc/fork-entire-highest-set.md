# A terminal wall contains the entire top on the forked face tree

Research directed by Taylor Bereiter. Mathematical development, computation and internal verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

Stand a uniformly filled convex seventeen-edge polyhedron on its unique stable face. Assume it also has a unique unstable corner and nondegenerate equilibria as in the Gömböcedron problem. Suppose its canonical face tree has the long branch \(0,1,2,3,4,5\), the two terminal children 6 and 7 of wall 5, and the short branch \(0,8\). **One of walls 6 and 7 must contain the entire highest part of the solid.** The statement includes a unique highest corner and a horizontal highest edge with two tied endpoints. The terminal wall may depend on the realization.

Previous proofs placed every highest edge on a single terminal wall. They also did this for a unique highest corner unless precisely five walls show from overhead. The remaining exception comprised 2,689 corner placements on 2,484 of the 13,742 marked configurations carrying this tree. None of these exceptional corners was the designated unstable corner. The calculation below eliminates all 2,689 placements. Combined with two earlier physical certificates, it also eliminates three entire marked arrangements. The existence of a seventeen-edge Gömböcedron and the minimum edge count remain open. [Previous highest-edge theorem](forked-tree-highest-edges.md) · [Canonical face trees](overhead-facets.md)

## The same body coned from three points

Put the uniform volume centroid at the origin. Write wall \(i\) as \(q_i\cdot x\le1\) and scale the physical body so \(\lVert q_0\rVert=1\). Let \(c_i\) denote the area centroid of that wall. Let \(b_i\) be the volume fraction of the pyramid from the origin to the wall and \(U_i=4b_i\).

For **any point** \(X\) in the solid, decompose the solid into pyramids from \(X\) to its walls. Their individual volume fractions and first moments give

\[
\beta_i^X=b_i(1-q_i\cdot X),\qquad
\sum_i\beta_i^X=1,\qquad
3\sum_i\beta_i^X c_i=-X.
\]

Indeed, moving the apex from the origin to \(X\) multiplies the height over wall \(i\) by \(1-q_i\cdot X\). The pyramids partition the solid up to common boundaries. The centroid of the pyramid over wall \(i\) is \((X+3c_i)/4\), also for a polygonal base. When \(X\) lies on a wall, that pyramid has volume zero. The uniform-centroid support inequality \(-3\le q_i\cdot X\le 1\) yields \(0\le\beta_i^X\le U_i\). Thus these are nonnegative weights with bounded complements, simultaneously for every choice of apex. The numerical model uses them for the highest corner \(p\), for the standing foot \(q_0\), and in one case for the physical uphill parent \(y\) of \(p\).

## Four mandatory contact triangles

If a highest corner outside the terminals existed, use the ratio \(A=-q_0\cdot p\) of its centroid-to-top distance to the centroid-to-base distance. The earlier two-arm bound requires \(577/200<A\le3\). The opposite ray meets the dual polygon of its incident wall normals at \(-q_0/A\). Deleting label 5 leaves a four-step branch and a one-step branch, whose convex hull cannot reach the opposite ray at radius \(1/3\). The closed triangle of label 5 and its two neighboring labels in the dual polygon must therefore contain the ray. Call this triangle the mandatory ear. This argument permits a zero weight on a triangle boundary. [Two-arm angular bound](sharp-two-arm-ray.md) · [Previously certified triangles](six-roof-terminal-vertices.md)

The earlier five-wall proof and its cyclic triangulation check leave six incident-wall sets. The following numbers count possible choices of the highest physical corner. The labels have the same meaning across different marked face maps.

| Incident walls | Mandatory ear | Corner placements |
| --- | --- | ---: |
| 1, 3, 5 | 135 | 8 |
| 1, 2, 3, 5 | 135 | 99 |
| 2, 3, 5 | 235 | 340 |
| 2, 4, 5 | 245 | 287 |
| 2, 3, 4, 5 | 245 | 483 |
| 3, 4, 5 | 345 | 1,472 |

Coning the same body from the highest corner and the standing foot excludes ears 135, 245 and 345 throughout the full height range, using two closed intervals per triangle. This eliminates 2,349 possible corner placements.

For each of the 340 remaining placements, the actual uphill edge from \(p\) to its parent \(y\) is the intersection of physical walls 2 and 5. The atlas checker reconstructs this edge from the original nine-edge physical tree, independently of the centroid calculation. Thus \(q_2\cdot y=q_5\cdot y=1\) and \(p\cdot y\ge\lVert p\rVert^2\). The standing height at \(y\) is no larger than the height at \(p\). The pyramid formulas at the third point \(y\) use the same nine area centroids. They rule out this marked contact throughout the six intervals with successive endpoints

\[
577/200,\quad 29/10,\quad 233/80,\quad 117/40,\quad
59/20,\quad119/40,\quad3.
\]

This exhausts every possible corner outside the terminal walls. For six or four visible walls that conclusion already held. If the highest set is an edge, the earlier whole-edge result places it in a single terminal wall. A highest face parallel to the standing face was excluded separately. [Whole-edge and rooted-peak argument](forked-tree-highest-edges.md) · [Parallel-face exclusion](no-parallel-resting-face.md)

## Three whole marked arrangements

In the three arrangements below the physical tree has a seven-step arm and a two-step arm. Number it by following the long arm first from its root. In each, the stable face has cyclic labels 0, 1, 2, 4, 5. The only nonbase vertices on the terminal walls have physical tree labels 3 and 6. Two earlier exact physical certificates exclude these two choices of highest corner when \(A\ge207/100\). The present fork requires \(A>12/5\), so both certificates apply. [Prior physical certificates](two-highest-assignment-exclusions.md) · [Fork height lower bound](stable-face-support-width.md)

| Layout | Physical tree mask | Unstable corner | Stable face | Possible highest vertices in atlas labels |
| ---: | ---: | ---: | ---: | --- |
| 19 | 119716 | 2 | 5 | 3 and 9 |
| 243 | 119697 | 2 | 5 | 7 and 9 |
| 265 | 99699 | 8 | 3 | 3 and 7 |

All three were present in the 61,534-assignment ledger after the layout-14 exclusion. Applying these exclusions alone leaves 61,531 marked arrangements on the same 513 layouts. Other markings of layouts 19, 243 and 265 remain. [Starting census](layout-14-joint-geometry.md)

## What the integer proof checks

The model represents each \(q_i\), the top \(2p/41\), and each true area centroid \(2c_i/41\) using bounded Gram vectors. Scaling by \(2/41\) uses the published radius bound. Each nonnegative weight \(\beta_i^X\) and its complement \(U_i-\beta_i^X\) splits the existing matrix for \(U_i\). The opposite-ray contact constraints, support on true walls, and earlier area-moment bounds continue to use the same weights and wall centroids. For the third apex, auxiliary matrices share the same parent \(2y/41\) and the same ten underlying geometric vectors. This permits testing all three pyramid decompositions without knowing the coordinates of a realization. [Radius normalization](seventeen-edge-radius-20-5.md) · [Earlier moment and contact model](forked-tree-highest-edges.md)

For a hypothetical solid its true Gram matrices and weights satisfy these necessary equations. Each rational certificate combines the equations and inequalities to contradict positive semidefiniteness. The checker reconstructs the 3,594 integer matrices from the twelve new certificates and checks positivity in two pivot orders with zero rounding charge, after first authenticating and rerunning the predecessor proof. Independent direct determinant integrations also reconstruct the apex volume fractions and moment formula for 79 choices of \(X\) on three rational convex bodies, including an oblique pyramid. Those controls verify the implementation. The general identity follows from the pyramid centroid calculation.

Extract the companion and run `python -B -S verify_apex.py`. It uses the Python standard library without numerical optimization. The earlier full-edge proof, its atlas and the earlier height and contact certificates are included. [Download the proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-fork-entire-highest-set.zip)
