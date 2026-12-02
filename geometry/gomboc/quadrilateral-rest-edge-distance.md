# How far a quadrilateral resting face must extend from its balance point

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. Computational preprint awaiting external mathematical review.

Let a convex quadrilateral contain a point \(z\) in its interior. Suppose that exactly one of its four edges has the perpendicular from \(z\) landing strictly between the endpoints. Write \(h\) for the distance to this edge and \(L\) for the distance to the farthest corner, both measured from \(z\) in the plane. Then

\[
L/h\ \ge\ 10+6\sqrt3.
\]

If that farthest corner belongs to the distinguished edge, then \(L/h\ge49\). Both lower bounds are sharp. The statement allows a perpendicular to land at an endpoint of another edge. [Two near-sharp rational quadrilaterals and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-quadrilateral-rest-edge-distance.zip)

**Application to a homogeneous nine-face solid.** Normalize its volume centroid to the origin and its inradius to \(r\). Suppose its nondegenerate stable face has exactly one incoming polar comparison among all other faces and is the only stable face. The corresponding neighboring wall meets the resting plane along a line at distance **greater than \(r/2\)** from the stable point. In two of the three possible comparison diagrams the distance exceeds **\(3r/4\)**. These bounds apply to any shape of resting face and impose no outer-radius or edge-count assumption. In the no-saddle prize class a quadrilateral with this one incoming comparison would therefore need more than \(24.5r\) of planar reach if its farthest corner were on that edge. Every homogeneous nine-face prize body satisfies \(R/r<23\), so that placement is impossible at every edge count. [Nine-face radius bound](ten-arrow-triangular-rest.md) · [Polar comparisons and the planar edge-foot test](triangular-rest-two-return-walls.md)

## Two paths around the point

In the plane put \(z=0\) and call its perpendicular foot on the distinguished edge \(p\). The three other edges each point uphill from one endpoint for the squared distance, allowing derivative zero at the start. A corner cannot have two outgoing uphill edges. The direction toward the interior point is a positive combination of its two edge directions and has strictly negative radial derivative. The three oriented edges therefore form a path graph directed toward its one sink, the unique farthest corner. Splitting the distinguished edge at \(p\) gives two ascending paths from \(p\) to that corner. Their positive numbers of steps \(j,k\) satisfy \(j+k=5\).

Write \(\theta\) for the smaller angle at zero on any of those steps \(a\to b\). All such angles belong to \((0,\pi/2)\), since \(a\cdot b\ge |a|^2>0\). The angular gaps along the two paths together sum to \(2\pi\) because the boundary surrounds zero. On a single step \(|b|/|a|\ge1/\cos\theta\). For \(K=L/h\), concavity of \(\log\cos\) on this interval gives

\[
2\pi\ \le\ j\arccos(K^{-1/j})+k\arccos(K^{-1/k}).
\]

The right-hand side is strictly increasing. When the sink is on the distinguished edge the step counts are 1 and 4. At equality, \(t=1/K\) satisfies \(t=8t-8\sqrt t+1\) by the quadruple-angle identity. The solution with total turn \(2\pi\) gives \(K=49\). In the other placement \(j,k=2,3\). Equality gives \(2t-1=4t-3t^{1/3}\), with \(t^{1/3}=(\sqrt3-1)/2\), hence \(K=10+6\sqrt3\). In each case substitution puts the longer branch angle between \(\pi\) and \(2\pi\), selecting the stated solution.

For sharpness take \(p=(1,0)\). For the interior placement put \(j=2,k=3\), choose the equality value \(K_*\), and advance by equal angles \(\arccos(K_*^{-1/j})\) counterclockwise on one branch and \(\arccos(K_*^{-1/k})\) clockwise on the other. On a branch of \(s\) steps take successive radii \(K_*^{i/s}\) for \(1\le i\le s\). Each step is tangent to the circle through its start, and the branches meet at their common farthest corner. Their first segments lie on the single line \(x=1\). Consecutive segments along either branch turn strictly as they go around the polygon. At their meeting, the incident rays toward the two preceding vertices lie on opposite sides of the inward radius and point strictly inward along it. This gives a convex quadrilateral with zero strictly inside. The same construction works for the endpoint placement with \(j=1,k=4,K_*=49\). The other edges' perpendiculars land at endpoints, which is allowed in the theorem. The archive checks strictly nonzero derivatives on those other edges in integer-coordinate examples with ratios below 20.4 and 49.01 respectively.

## The distance to the returning wall

Scale to \(r=1\) and write the walls as \(q_i\cdot x\le1\), ordered by decreasing \(|q_i|\). The stable point is \(q_0\), with \(|q_0|=1\). A comparison \(i\to j\) requires \(q_i\cdot q_j\ge |q_i|^2\). The nine-face tree and arrow censuses imply just three ordered diagrams if precisely one comparison enters 0. All contain the chain through labels 0 to 7. Label 8 points to 6, to 7, or to both. The returning wall is 1. It shares an edge with wall 0 because its only uphill target is 0 and a nonmaximal polar vertex has an uphill incident edge. [Rooted tree census](polar-coupled-280.md) · [Arrow ceiling](nine-face-weighted-arrow-census.md)

Set \(u=q_0\cdot q_1,\ v=|q_1|^2\). The gradient of the second wall equation within the resting plane has length \(\sqrt{v-u^2}\), so the distance from \(q_0\) to the intersection line is \(h=(1-u)/\sqrt{v-u^2}\). To exclude \(h\le b\), set \(c=b^{-2}\). The assumption would give \(v\ge c(1-u)^2+u^2\), and hence every tangent inequality

\[
v+[2c-2(c+1)a]u+(c+1)a^2-c\ \ge\ 0,\qquad a=0,\tfrac1{16},\ldots,1.
\]

The exact verifier appends these 17 rows to the published nine-face centroid and stable-foot system, including their products with the nonnegative centroid weights. For diagrams 68 and 104 it checks \(b=3/4\) with 163 matrix blocks apiece. For diagram 69 it checks \(b=1/2\) with 67 blocks. In each case the integer certificate has zero rounding charge and every block is positive definite under fraction-free elimination. The data include the three certificates, the authenticated base checker, the reference tree catalog and two planar examples. Extract the archive and run **python -B -S replay.py** with assertions enabled. [Centroid weight equations](stable-foot-weight-census.md) · [Certificate archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-quadrilateral-rest-edge-distance.zip)
