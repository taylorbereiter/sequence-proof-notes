# How thin can a solid with ten vertices and one unstable corner be?

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Computational preprint. External mathematical review is pending.

The 4,686-byte proof archive has SHA-256 `53e9318f586ca1f79e45e45f9c8d726f01a513c48795b0a577fa3b6d2fdddd19`. [Download the proof and rational checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-transverse-spread.zip)

Let a convex three-dimensional polyhedron of uniform density have ten vertices and exactly one strictly unstable corner about its volume centroid. Write $R$ for the largest distance of a vertex from that centroid.

* For every line through the centroid, some vertex lies at distance greater than $5R/14$ from the line. In some direction perpendicular to that line, the solid has width greater than $10R/21$.
* One plane through the centroid contains a circular disk of the solid, centered at the centroid and of radius greater than $5R/42$.
* For every affine line $L$, the sum of squared distances from the ten vertices to $L$ exceeds $50R^2/441$.

These bounds hold for any number of stable resting faces. They force a substantial spread in two directions. The bounds allow the thickness perpendicular to the disk to be small.

## A path from the opposite side of the solid

Use the centroid as origin, and write $a$ for the farthest vertex. It is strictly unstable, since $a\cdot v<|a|^2$ for every other vertex $v$. The centroid asymmetry theorem in dimension three gives $-P/3\subseteq P$. In particular $-a/3$ belongs to the solid. Express this point as a convex combination of the vertices. At least one vertex $y$ satisfies $(-a/3)\cdot y\ge|a/3|^2$. Take the segment to such a vertex, omitting it if the starting point itself is a vertex. At each vertex other than $a$, the failure of strict instability gives a next vertex $y$ with $x\cdot y\ge|x|^2$. Along each nonzero segment the radius increases between endpoints and never decreases between them. There are at most ten segments before the path reaches $a$.

If a step has angular turn $t$ about the origin, the endpoint radius divided by the starting radius is at least $\sec t$. This holds also for a prefix ending inside a segment, by taking the dot product with the direction at the start. The spherical triangle inequality and convexity of $\log\sec$ show that a prefix with angular displacement $\theta$ and at most $n$ segments has radius at least $(R/3)\sec^n(\theta/n)$. Shorter paths can be padded with steps of zero angular turn. [Earlier path argument and centroid convention](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/nine-vertex-roundness.md)

## Projection onto a plane perpendicular to any prescribed axis

Choose the sign of the axis to make its angle $\beta$ with $a$ at most $\pi/2$. If $\sin\beta>5/14$, the farthest corner itself gives the assertion. Otherwise $\beta<0.37$. The path from $-a/3$ to $a$ crosses the plane through the origin perpendicular to that axis. At a crossing, the angular displacement from the start is at least $\pi/2-\beta>1.2$. Its radius exceeds $(R/3)\sec^{10}(0.12)>5R/14$. Its full radius is transverse to the axis. Maximizing the corresponding linear projection over the polyhedron yields a vertex at least that far out. The inclusion $-P/3\subseteq P$ supplies a point one third as far in the opposite direction, giving the strict width bound.

For an affine line parallel to the given axis, choose this transverse direction. Two vertices have projected coordinates separated by more than $10R/21$. For any projected location of the line, the sum of the two squared coordinate differences is at least half the squared separation. This proves the affine-line bound.

## A disk in an actual central section

Take the axis in the direction of $a$. The path crosses $a^\perp$ at a point $x$. The final segment to $a$ lies strictly in the positive half-space $a\cdot y>0$, since its starting point $b$ satisfies $a\cdot b\ge|b|^2>0$. The prefix to $x$ therefore uses at most nine segments. Put $t=|x|/R$; the path bound gives $t\ge\sec^9(\pi/18)/3$. The plane spanned by $a,x$ contains all four points $a,-a/3,x,-x/3$. The distance from the origin to the closest side of this quadrilateral equals $Rt/(3\sqrt{1+t^2})$, as seen from its two perpendicular diagonals. The convex hull thus contains a centered disk of radius greater than $5R/42$.

## A matrix inequality for every affine line at once

Write $G_{ij}=x_i\cdot x_j$, let $C=I-\mathbf1\mathbf1^T/10$, and put $H=CGC$. The squared residual of the best-fitting affine line equals $\operatorname{tr}H-\lambda_{\max}(H)$ by orthogonal projection through the arithmetic mean. The conclusions above give the positive-definite matrix inequality

$$441\big[(\operatorname{tr}H)I-H\big]-50G_{aa}I\ \succ\ 0.$$

For a fixed rooted shadow tree of depth $d$, the path has at most $d+1$ segments, and at most $d$ before crossing $a^\perp$. The companion program gives separate rational bounds for all six depths represented among the 46 surviving rooted shapes. It also verifies the constants above and checks a linear Gram implementation of the matrix inequality. Run `python -B -S e17dual_second_spread.py` after extracting the archive. [Proof and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-transverse-spread.zip) · [Previously verified tree shapes](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-673-shadow-trees.zip)
