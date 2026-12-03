# Cutting back to two original corners of the 278-edge solid

Research directed by Taylor Bereiter. Mathematical development and verification by OpenAI Codex. December 3, 2026. External mathematical review is pending. The reference solid descends from Tancredi Schettini Gherardini's MIT-licensed construction.

**Of the 278 original edges, at most twelve can even join the two strictly retained vertices of a qualifying single-cut remainder after the first three tests below.** Original vertices in the cutting plane are allowed in any number. The first tests exclude 540 of 556 oriented choices of the higher corner and its neighbor. A separate construction shows that diameter and width alone leave genuine geometric possibilities on two of the twelve edges. The minimum edge count remains open.

A subsequent computation rules out every one of the sixteen ordered cases on those twelve edges. Together the two proofs exclude this entire cutting method on the specified input. [Completion of all sixteen orders](two-corner-cap-families.md)

## The base polygon and the height order

Use the cut as the new base and let a,b be the only original vertices strictly above it. They are adjacent. If one is lower, it has an uphill original edge toward the only higher vertex. If they are tied at the top, they form the endpoints of the exposed top edge. All remaining vertices of the clipped solid lie on the base, including original vertices lying exactly on the plane. A plane leaving just one original vertex strictly above it instead gives a pyramid, a family previously excluded. [Pyramid theorem](pyramids.pdf)

Write d and e for the two original vertex degrees. Each of the d+e−2 original edges from these vertices toward the cutting plane has one intersection on the base. If c original vertices on the plane were neighbors of both a and b, the base has exactly d+e−2−c distinct corners and the solid has d+e−c corners. The original facets surviving are precisely those incident to a or b, which have two common facets. With the new base the face count is d+e−1. Hence the edge count is 2(d+e)−3−c. Whenever d+e ≤ 10, the earlier theorem for a face containing all but two vertices of a homogeneous polyhedron with at most ten vertices guarantees at least two strictly unstable corners. This excludes 444 oriented pairs. [Two vertices outside a face](ten-vertex-octagonal-face-family.md)

## Two width tests for all placements of the plane

Order the pair so that a has maximum height h above the cut. Use either order in case of a tie. The diameter D is at least the length of ab and the minimum width w is at most h. For each pair use the edge upper bound 2(d+e)−3 in the project's finite-edge width inequality, which supplies a strict necessary upper bound T on D/w. [Diameter–width inequality](diameter-width-nine.md)

For the first test, take two nonzero positive combinations of edge vectors from a toward its original neighbors other than b. Each ray reaches the cutting plane while still in the polyhedron. Indeed each such original edge reaches the plane and its crossing points belong to a convex base polygon. Every positively combined ray meets the convex hull of those crossings. For angle θ between the two rays, their intersection points on the plane have separation at least 2h tan(θ/2). To see this, write their lengths from a as L and M and the joining side as s. In their triangle the altitude from a to the joining line is LM sin(θ)/s and is at least h. The squared cosine law gives

$$
\frac{s^2}{LM\sin\theta}
=\frac{L/M+M/L-2\cos\theta}{\sin\theta}
\ \ge\ 2\tan(\theta/2).
$$

Thus an angle with 2 tan(θ/2) ≥ T excludes every cut of that order. Integer weights and squared rational dot products certify 71 orders by this test.

For the second test let x be a convex combination of original vertices different from a and b, with an additional nonnegative multiple of b−a. Its height is at most zero, since these vertices are all on or below the plane and b is no higher than a. Hence |x−a| ≥ h. The inequality |a−b| ≥ T |x−a| excludes another 25 orders. The exact witnesses use at most three rejected original vertices each. These counts reflect the order in which the verifier applies the tests.

The sixteen surviving orders lie on the following twelve edges. The identifiers use the canonical vertex order from the certified 278-edge specimen.

| Original edges |
|---|
| 1–119, 11–18, 11–56, 23–119 |
| 79–87, 80–129, 80–142, 116–142 |
| 119–126, 119–127, 119–141, 119–148 |

## Two explicit limits of the width method

On 80–142 there is a rational cutting plane giving a 41-edge remainder with D/w < 7.70. On 116–142 another gives a 57-edge remainder with D/w < 8.53. Both pass the finite-edge necessary inequality for their edge count. Both have exactly three strictly stable faces and four strictly unstable corners at their own uniform centroids.

The verifier bounds directional widths from below by flooring the coordinates on a 2⁻³⁶ grid and accounting for the loss in both support heights. For the integer hull the least width is the distance from the origin to a nearest facet of its difference body. Each such facet has two independent directions from corner pairs of the integer hull. The checker covers every one of the resulting normal directions. It also reconstructs the two true rational hulls and obtains their equilibrium counts by direct mass integration. The first interval check excluded eight of eighteen full-dimensional parameter tetrahedra on 80–142 and nineteen of fifty-eight on 116–142. The later complete checker covers both families using the original retained corners and their actual neighboring faces.

Run `python -I -B -S replay.py` in a fresh extraction. Only the optional witness discovery script uses NumPy and SciPy. The exact input, witnesses, case markers and source license accompany the standard-library verifier. [Download both proof checks and the two explicit controls](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-strictly-retained-corners.zip) · [The project's 278-edge specimen](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)
