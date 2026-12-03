# Diameter and minimum width at seventeen edges

Research directed by Taylor Bereiter. Proof development and computational verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

**Every qualifying 17-edge solid satisfies D/w < 7.594**, where D is the greatest distance between two points of the body and w is its smallest thickness between parallel planes. The preceding bound was 7.780. If D/w ≥ 7.525, the physical uphill tree must be an undirected path, rooted at or one step from an endpoint. The polar tree then has its unique seven-edge arm. This leaves 5,024 of the 55,922 current marked assignments on 499 layouts. At D/w ≥ 7.591 the physical path must be rooted at an endpoint, leaving 528 assignments on 265 layouts. The bound concerns homogeneous convex polyhedra in the nondegenerate prize class. [Earlier diameter and width proof](diameter-width-nine.md) · [Current 17-edge census](layouts-145-and-284.md)

## Coupled bounds at the crossing

Put the volume centroid of the body P at the origin, and form its polar Q. Write A = D/w, let e point along a diameter, and let n be a minimum-width direction. Put r = D/4 and t = 4/(3w). The two points ±re belong to P and ±tn belong to Q. The volume centroid gives −P/3 ⊆ P and −Q/3 ⊆ Q. In particular, every physical point z satisfies |z| ≤ 3r, since the distance between z and −z/3 is at most D. The starting-pair construction and centroid inclusion are proved in the [diameter–width note](diameter-width-nine.md).

From each start choose a first vertex whose projection onto the starting direction is at least the starting radius. It exists by convexity. If the start is itself that vertex, the first segment has zero length and can be dropped. Then follow a fixed rooted ascent tree. On each directed segment starting at p and ending at q we have p·(q−p) ≥ 0. Stop both walks at their first common tree vertex and join one to the reverse of the other. Each joined path connects opposite directions on the sphere. Their images in the real projective plane must meet because the mod-two intersection of the nonzero class with itself is one. Let x and y be the physical and polar crossing points. For A > 3 their directions are opposite, since |x||y| ≥ rt = A/3 > 1 and x·y ≤ 1.

Put U = |x|/r and V = |y|/t. We have U,V ≥ 1 and AUV ≤ 9 by support of −x/3. For the angular displacements θ and φ from the starts of the branches containing x and y, support against the two signs of each opposite-body start gives

$$
\theta\ \ge\ \arccos(3/(AV)),\qquad
\phi\ \ge\ \arccos(3/(AU)).
$$

Along an uphill segment turning through angle α the radius increases by a factor of at least sec α, also on a prefix of that segment. For a path of at most m segments define $G_m(s)=\sec^m(s/m)$. Convexity of log sec and the spherical triangle inequality give growth at least $G_m(s)$ when the displacement is at least s. If the physical and polar trees have heights d and h, the branches have at most d+1 and h+1 segments. Starting at U = V = 1 as lower estimates, repeatedly substitute each raw growth lower bound in the opposite angular inequality. All quantities used as lower bounds increase monotonically with the tested value of A.

## A physical tree with just one child at its root

If the crossing is reached within d physical segments, U ≥ $G_d(\theta)$. Otherwise the current segment is the last of a d+1 segment walk from a first vertex at depth d to the root z. The opposite branch must have z as its first vertex. Any other first vertex would already meet this branch at or below the only child of z. Thus z projects at least r onto the opposite starting direction. Since |z| ≤ 3r, the angle of z from the active start is at least arccos(−1/3), which exceeds 1.9 radians.

Write δ and ε for the turns from the start of the active segment to x and from x to z. They satisfy ε ≥ 1.9−θ and δ+ε < π/2 on a nonconstant segment with positive turn. Projection along the starting radial direction is nondecreasing on the line, giving

$$
B=\frac{z\cdot(x/|x|)}{|x|}
\ \ge\ \frac{\cos\delta\cos\epsilon}{\cos(\delta+\epsilon)}
\ =\ \frac{1}{1-\tan\delta\tan\epsilon}.
$$

The formula also holds for a radial segment with zero turns. Since −z/3 lies in P, support against y yields AUVB ≤ 9. For θ ≤ 1.5 and d ≥ 5 we have ε ≥ 0.4 and $\tan(\theta/d)<0.4$. The physical prefix before the current segment turns by at least $(\theta-\delta)_+$. The derivative of $\log G_d(s)$ is $\tan(s/d)$. Its supporting-line inequality, followed by $\log B\ge\delta\tan\epsilon$, proves

$$
\log(UB)\ \ge\ \log G_d((\theta-\delta)_+)+\delta\tan\epsilon
\ \ge\ \log G_d(\theta).
$$

For θ ≥ 1.5 use U ≥ $G_{d+1}(1.5)$. With θ bounded below by L from the raw iterations, a final product test may therefore use $\min(G_d(L),G_{d+1}(1.5))$ on the physical side. For a shorter prefix take B = 1. Only the last product uses this improvement.

## The six exact tests

Each row excludes A at or above its threshold. A raw row allows any smaller tree heights as well. A one-child row uses the indicated physical height and permits smaller polar heights.

| Threshold for A | Physical d | Polar h | Physical root test |
|---:|---:|---:|---|
| 7.594 | 9 | 7 | one child |
| 7.591 | 8 | 7 | raw |
| 7.525 | 8 | 6 | raw |
| 7.525 | 9 | 6 | one child |
| 7.525 | 7 | 7 | raw |
| 7.525 | 8 | 7 | one child |

In the surviving census a 17-edge body has ten physical vertices and nine polar vertices. Its physical tree has height at most nine and its polar tree at most seven. A physical tree of height nine is a path rooted at an endpoint. On ten vertices, a tree of height eight whose root has two children consists of the eight-edge path to the deepest vertex and one extra leaf at the root. Thus its undirected tree is also a path. There is only one allowed polar tree of height seven. These facts and the six strict contradictions give the two conditional counts. [Tree classification and earlier radius restrictions](seventeen-edge-radius-twenty.md)

Extract the archive and run `python -I -B -S check_aspect.py`. The verifier brackets each inverse cosine by rational bisection and alternating Taylor bounds, checks all six strict products, and reconstructs the tree depths from the exact atlas and census. The interval for the prize minimum remains 17 through 278 edges. [Download the checker, atlas and census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-diameter-7594.zip)
