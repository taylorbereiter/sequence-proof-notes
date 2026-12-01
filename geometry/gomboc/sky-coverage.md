# How much of the sphere can one corner cover?

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

For a convex polyhedron and an interior point, let $R$ and $r$ be the outer and inner concentric radii about that point. Write $K=R/r$. A polyhedron with nine corners and just one strictly unstable corner must have **$K>3$**. For a homogeneous polyhedron in the nondegenerate prize class with seventeen edges, **$4.5<K<20.5$** about its volume centroid. A prize-class polyhedron with **$K\le 1.0446$ requires at least 676 edges**. In particular, sufficiently close approximations of the project's smooth quartic cannot improve on the existing polyhedral construction. The bounds at 3 and 1.0446 use no assumption about density when applied to the unique unstable corner. [Earlier upper ratio bound](seventeen-edge-radius-20-5.md) · [Quartic radius estimate and continuity](nine-vertex-roundness.md)

## A cap for each corner

Move the reference point to zero and scale the inscribed ball to radius one. For a vertex $x$ take the spherical cap $C(x)=\{u\in S^2:u\cdot x\ge1\}$. These caps cover the unit sphere because the support function in every direction is at least one. Areas below are divided by $2\pi$, so the whole sphere has area two, and a cap belonging to a vertex at radius $X$ has area $1-1/X$.

The farthest vertex is strictly unstable, since its inner product with every other vertex is strictly less than its squared norm. If it is the only strictly unstable vertex, every other vertex $x$ can choose a parent $y\ne x$ with $x\cdot y\ge |x|^2$. Each such move strictly increases the radius, so the choices form a tree rooted at the farthest vertex. Add the root cap first and the other caps after their parents. A child adds at most the area of $C(x)\setminus C(y)$.

For $|x|=X$ and $|y|\le P$, put the child on the positive $z$-axis. The longitudinal component of the parent is at least $X$, and its transverse component is at most $\sqrt{P^2-X^2}$. The half of the child cap facing the parent's transverse direction is already covered by the parent. On the other half, increasing the transverse component and decreasing the longitudinal component makes the added region larger. Thus the extremal parent has components $(\sqrt{P^2-X^2},0,X)$.

Measure azimuth $\phi$ from the direction away from its transverse component, and use symmetry to take $0\le\phi\le\pi/2$. Write $b=\sqrt{P^2-X^2}\cos\phi$. A new point at height $z\ge1/X$ must have $Xz-b\sqrt{1-z^2}<1$. The left side increases with $z$ and reaches one at

$$Z(X,b)=\frac{X+b\sqrt{X^2+b^2-1}}{X^2+b^2}.$$

Spherical area in azimuth and height coordinates is $d\phi\,dz$. The sharp one-step bound in normalized units is therefore

$$I(X,P)=\frac1\pi\int_0^{\pi/2}\big[Z(X,\sqrt{P^2-X^2}\cos\phi)-1/X\big]d\phi.$$

For numerical bounds take $l\le X\le h$, replace $P$ by a known upper bound, use $l$ in both arguments of $Z$, and use $1/h$ for the bottom height. The defining monotone equation for $Z$ shows this increases the bound. The left endpoints of equal azimuth intervals give an upper sum because $Z$ increases with $b$. The checker uses an upper Taylor polynomial for cosines, the lower bound $333/106<\pi$, integer square roots rounded upward, and directed rational rounding. At $K\le3$ the largest addition in 1,024 radius bins and 128 azimuth intervals is at most $1055008339/6400000000$. Even the root cap and eight such additions have total area below two. [Closed form for the one-step maximum](sharp-cap-increment.md)

## The nine faces of a seventeen-edge candidate

The polar about the volume centroid has the same radius ratio. For a prize-class solid it has a unique strictly unstable vertex corresponding to the unique stable face. Earlier theorems force a seventeen-edge candidate to have ten vertices and nine faces and exclude 253 of the 286 rooted tree shapes for its nine polar vertices. [Nine-corner exclusion](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-complete.zip) · [Polar tree exclusions](polar-253.md)

For each of the 33 remaining trees, split $[1,4.5]$ into 320 radius intervals. For a prescribed parent interval, maximize the sum of the child's area increment and all its descendants' increments over child intervals no higher than the parent's. Distinct children can maximize independently for this upper bound. Start with the cap bound for a root of radius at most 4.5. For every edge use 80 azimuth intervals in the preceding calculation. The largest upper bound over all 33 trees is $15949149197/8000000000<2$. Consequently a nine-faced homogeneous solid in the prize class requires $K>4.5$, even without fixing its vertex count. In the seventeen-edge case the earlier crossing argument supplies the other end, $K<20.5$.

## A stronger count close to the sphere

Start at the point on the inscribed sphere antipodal to the root and follow shadow steps to the root. The first step exists by writing the starting point as a convex combination of vertices. From a nonroot vertex the unique-instability hypothesis supplies the next step. Positive radius growth makes the successive vertex endpoints distinct. These chosen edges can be extended to a full shadow tree by assigning parents to the remaining vertices.

Let $n$ be the number of vertex endpoints, $s_i$ the logarithm of their radii, $s_0=0$ and $S=\log K$. The angle $\theta_i$ between successive directions satisfies $\cos\theta_i\ge e^{s_{i-1}-s_i}$. Since $-\log\cos t\ge t^2/2$, the total squared turn is at most $2S$. The path joins antipodes, so Cauchy–Schwarz gives $n\ge \pi^2/(2S)$.

The caps on this path have increasing angular radii $\delta_i=\arccos(e^{-s_i})$. Moving a spherical cap of angular radius $\delta<\pi/2$ through a great-circle arc of length $\theta<\pi/2$ adds at most $2\theta\sin\delta$ in ordinary area. In coordinates with the arc on the equator, its neighborhood consists of a strip of area $2\theta\sin\delta$ and two endpoint half-caps. After moving a cap, enlarge it to the next radius. The enlargement costs telescope to the area of the root cap. These bounds hold also for the initial zero-radius cap. Using $\sin^2\delta_i\le2s_i$ gives

$$
\sum_i\theta_i\sin\delta_{i-1}
\le \sqrt{n\sum_i\theta_i^2\sin^2\delta_{i-1}}
\le \sqrt{4n\sum_i(s_i-s_{i-1})s_{i-1}}
\le S\sqrt{2n}.
$$

Thus the path caps have normalized area at most $1-1/K+S\sqrt{2n}/\pi$. Insert the remaining $V-n$ caps in parent-first order. At $K\le1.0446$, each adds at most $7800955/10^9$ by exact interval evaluation at the unique critical point of the one-step formula. If $V\le338$, the length bound forces $114\le n\le338$. For every such integer the sum of the path and remaining cap bounds is strictly less than two. The checker verifies all comparisons with rational upper bounds on the logarithm and square root. This proves $V\ge339$. Apply the same result to the polar to obtain $F\ge339$ when the solid also has one nondegenerate stable face and no other stable equilibria. Then Euler's formula gives $E=V+F-2\ge676$.

## Asymptotic form

For $K=1+\epsilon$ let $D_{\max}(K)$ be the greatest possible normalized increase from one child. The sharp one-step formula gives

$$D_{\max}(1+\epsilon)/\epsilon\ \longrightarrow\ \arctan(2/\pi)/\pi.$$

Indeed, set $c=1/K$, $t=1-a\epsilon$ in the unnormalized area formula. At its critical point $2c\sqrt{1-t^2}/(t\sqrt{t^2-c^2})=\pi$. This forces $a\to\pi^2/(\pi^2+4)$. Integrating the derivative from $t$ to 1 gives the limiting unnormalized area divided by $\epsilon$ as the integral of $\pi-2\sqrt{b/(1-b)}$ from zero to that limiting $a$. The integrands converge uniformly on every closed subinterval of $[0,1)$, including a fixed interval containing the limiting maximizer in its interior. Substitution $b=\sin^2 u$ evaluates the integral as $2\arctan(2/\pi)$.

Along any sequence for which $\epsilon V$ stays bounded, $n\le V$ implies $S\sqrt{2n}\to0$. The antipodal path needs $\liminf\epsilon n\ge\pi^2/2$, and the remaining caps must cover normalized area $2-o(1)$. Taking a subsequence attaining the lower limit gives

$$\liminf_{K\downarrow1}(K-1)V\ \ge\ \frac{\pi^2}{2}+\frac{2\pi}{\arctan(2/\pi)}.$$

The assertion is immediate if the lower limit is infinite. For solids with both unique equilibria, the same argument applies to $F$ by polarity, giving twice this constant for $(K-1)E$.
