# How much of a convex solid lies below its half-height

Research directed by Taylor Bereiter. Mathematical development and exact computations by OpenAI Codex. December 3, 2026. Working note awaiting external mathematical review.

Give a compact, full-dimensional convex solid uniform density. Normalize any linear height coordinate so the two supporting planes have heights zero and one. Let \(\mu\) be the height of the center of mass, and let \(U\) be the fraction of the solid's volume above height \(1/2\). Then

\[
                          \mu\ \ge\ \frac9{50}+\frac{14}{25}U .
\]

The ordinary cone with its base at zero and its apex at one has \(\mu=1/4\), \(U=1/8\) and attains equality. This establishes the displayed pair of constants. We do not claim the coefficient \(14/25\) is the largest possible with equality on this cone.

## Reduction to pairs of tents

The square root \(F(z)\) of the area of the horizontal section is concave by the Brunn–Minkowski theorem in two dimensions. It is nonnegative and bounded. Approximate it by its piecewise-linear concave interpolants. Pointwise convergence at interior points and dominated convergence suffice for every integral here.

Every nonnegative piecewise-linear concave function on the unit interval is the nonnegative sum of its endpoint chord and triangular tents. In detail, take \(T_a(z)=\min(z/a,(1-z)/(1-a))\) for \(0<a<1\), and \(T_0=1-z,\ T_1=z\). At each interior knot \(a\), the downward jump in derivative multiplied by \(a(1-a)\) is the coefficient of \(T_a\). The remaining affine function is the line between the two original endpoint values.

After expanding the interpolant's square, it suffices to prove the nonnegativity of

\[
 I(a,b)=\int_0^1 \left(z-\frac9{50}-\frac{14}{25}{\bf 1}_{z\ge1/2}\right)T_a(z)T_b(z)\,dz
\]

for every \(0\le a\le b\le1\). Multiplying by \(a(1-a)b(1-b)\) replaces each interior tent by the polynomial piece \((1-a)z\) or \(a(1-z)\). The three domains \(a\le b\le1/2\), \(a\le1/2\le b\), and \(1/2\le a\le b\) fix all the integration breaks. The result on each domain is a polynomial of total degree at most six. To see the degree bound, the product contributes at most degree two in \((a,b)\), and integration of a cubic in \(z\) contributes at most four more powers of an endpoint.

The checker maps each domain onto a unit square using affine or bilinear coordinate functions. The degree in each new variable is at most six. It computes the integrals exactly by Simpson's cubic identity on each interval between consecutive breaks, interpolates the tensor polynomial at a seven-by-seven rational grid, converts the result to its Bernstein coefficients, and checks their nonnegativity. Bisection of one coordinate at a time uses the exact de Casteljau rule. The three domains require one, one and five final rectangles, respectively. Thus every interior knot pair is covered. As a knot tends to zero or one, its normalized tent has an almost-everywhere limit of the specified linear endpoint function and is bounded by one. Dominated convergence proves the missing endpoint cases despite the vanishing factor used to clear denominators. Finally integrate \(F^2\), which is the actual cross-sectional area.

## The resting orientation at seventeen edges

Let \(h\) and \(H\) be the distance from the volume centroid to the table and the total upright height when a seventeen-edge nondegenerate Gömböcedron stands on its unique resting face. Its bottom-half fraction is at least \((37/50-h/H)25/14\). The root-direction opposite support bound \(S>7/3\) gives \(h/H=1/(1+S)<3/10\). **More than \(11/14\) of the solid's volume therefore lies below half-height in the actual resting orientation.** Whenever \(h/H\le27/91\), including every case in which the long canonical face branch has depth six, the stronger lower fraction is \(2017/2548>79\%\). [Stable-face support bound](stable-face-support-width.md) · [Upright height and face branches](https://github.com/taylorbereiter/sequence-proof-notes/blob/617629a493f2d2d38cacd84c37800c5d06ac3541/geometry/gomboc/endpoint-face-path-complete.md)

For a canonical physical path branching into seven and two steps at the unstable corner, let \(S\) consist of the last three corners of the long arm. The same argument applies when these three corners branch in any manner below the fourth corner on that arm. The convex hull \(K\) of the other seven corners has volume strictly less than three quarters of the total. Since \(h/H<3/10\), the portion of the bottom half lying outside \(K\) has volume fraction strictly greater than \(1/28\). With the depth-six bound, the stronger strict fraction is \(53/1274\). [Quarter-volume theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/778b510/geometry/gomboc/two-arm-quarter-volume.md)

Let \(a\) be the smallest normalized height of a member of \(S\) or any of its true edge neighbors. The whole of the solid below level \(a\) belongs to \(K\). Indeed for any \(t<a\), the vertices of the clipped polytope at height at most \(t\) are original retained vertices or intersections of edges with the clipping plane. Both endpoints of each crossing edge are retained since each edge incident to \(S\) has height at least \(a\) everywhere. The original clipped solid is therefore contained in \(K\).

Every horizontal section has area at most three times the total volume in the unit-height normalization. The cones from any one section to any top and bottom points have disjoint interiors and their volumes sum to one third of its area. An omitted bottom-half fraction greater than \(l>0\) thus forces \(3(1/2-a)>l\). Some corner of the terminal neighborhood must have height strictly below \(41H/84\), or strictly below \(929H/1911\) for a depth-six polar tree.

The pinned 74,237-assignment census contains 20,081 such marked physical trees, including the branched variants. In 2,030 assignments the entire terminal neighborhood misses the resting face, making the necessary low corner an additional off-face corner. Of these, 1,413 have polar depth six and 617 have depth seven. These counts classify the scope of the condition. The calculation alone does not exclude any additional whole layout. [Pinned joint census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-wall-strip-face-path-joint-census.zip)

Extract the companion archive and run <code>python -B -S replay.py</code>. It verifies the included files, replays the uniform slice theorem and scalar bounds, and recomputes the terminal-neighborhood count from a bundled copy of the pinned joint census. [Download the proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-resting-half-volume.zip)
