# Why a regular base forces extra unstable corners

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 2, 2026. Research note awaiting external mathematical review.

**If the vertices of a convex polygon lie on a circle and its area centroid is the center of that circle, every homogeneous pyramid on the polygon has at least two strictly unstable corners.** The apex may have any positive height and any horizontal position. This includes every regular polygon and every centrally symmetric polygon inscribed in a circle.

For a regular base, the following are the **exact minimum counts when the apex itself is not strictly unstable**. Each minimum is attained at a positive height.

| Base sides | Smallest number of strictly unstable corners |
|---|---:|
| 3 through 12 | Every base corner |
| 13 | 10 |
| 14 | 8 |
| 15 | 9 |
| 16 and above | 8 |

## Two edges that neither endpoint can climb

Put the circle center at the origin, use circumradius $R$, and write the apex as $(p,H)$. The uniform volume centroid is $(c,H/4)$ with $c=p/4$. Choose a base corner $u$ farthest from $c$. Then $u\cdot c\le0$, since all base corners have norm $R$ and the origin is inside their convex hull. Every comparison from $u$ along a rim edge is strictly negative, since it is farthest. The comparison from $u$ to the apex is

$$
5u\cdot c-R^2-4|c|^2-H^2/4<0.
$$

Thus $u$ is strictly unstable. If the apex is also strictly unstable, the claimed two corners follow immediately.

Otherwise the apex has a nonnegative comparison toward some base corner $v$. In horizontal coordinates this requires $p\cdot(v-p)\ge H^2$, so $0<|p|<R$ and $|c|<R/4$. Every base corner $w$ now has $|w-c|\ge R-|c|>3|c|=|p-c|$. Its comparison toward the apex is strictly negative, even before subtracting $H^2/4$. Any other base corner can therefore avoid strict instability only through one of its two rim edges.

The directions of consecutive rim vertices bound arcs of angle less than $\pi$, because the circle center lies in the interior of the convex polygon. Choose the two rim chords whose arcs contain the two directions $c$ and $-c$. A direction coinciding with a vertex may use either incident arc. The chosen chords are distinct.

For either chord let $\phi$ be half its arc angle. Its midpoint is the perpendicular projection of the origin onto its line. The displacement of the projection of $c$ along that line is at most $|c|\sin\phi<R\sin\phi$, the latter being the chord's half-length. Hence that projection lies strictly between the endpoints. Both endpoints have strictly negative comparison toward the other. Removing the two chords divides the rim into two nonempty paths. A corner farthest from $c$ in each path has strictly negative comparison along every remaining incident path edge, and the removed edges and apex offer none. These two distinct corners are strictly unstable.

## The sharp uniform count for regular bases

Set $\phi=\pi/n$ for a regular $n$-gon, and let $\rho=|c|<R/4$ as above. For each edge with midpoint direction making angle $\alpha$ with $c$, the two endpoint comparisons toward one another are strictly negative exactly when

$$
\rho|\sin\alpha|<R\sin\phi .
$$

Call the number of such edges $b$. Each of the other $n-b$ edges offers a nonnegative comparison for exactly one endpoint. The apex offers none. Furthermore $c$ lies inside the polygon, since $\rho<R/4$ and the inradius is at least $R/2$. Thus $c-w$ is a positive combination of the two incident edge directions at every base corner $w$. Both comparisons at $w$ cannot be nonnegative, since $(w-c)\cdot(c-w)<0$. It follows that exactly $b$ basal corners are strictly unstable.

For $3\le n\le12$ we have $\sin\phi\ge\sin(\pi/12)>1/4$. Every edge satisfies the strict inequality, and all $n$ base corners are strictly unstable.

For $n\ge13$, put $\gamma=\arcsin(4\sin\phi)$. The arguments are in range since $\sin(\pi/13)<1/4$. Also $4\phi<\pi/2$ and $\sin(4\phi)<4\sin\phi$, so $\gamma>4\phi$. Every midpoint direction within angular distance $\gamma$ of $c$ or $-c$ satisfies the strict chord inequality. These two arcs are disjoint. Each has length greater than $8\phi$ and midpoint directions are spaced by $2\phi$, so each contains at least four.

When $n$ is odd, the midpoint directions and their opposites interleave to form one grid of spacing $\phi$. Counting that grid within $\gamma$ of the direction of $c$ counts the two arcs together. For $n=13$, $4\sin\phi>\sin(5\phi)$ gives $\gamma>5\phi$ and forces ten. For $n=15$, $4\sin\phi>\sin(9\phi/2)$ forces nine.

## Attaining each minimum

Set $R=1$ and put a base vertex at angle zero. Choose an apex projection direction $\beta$ making angle $\delta$ with its nearest base vertex. Its magnitude $s$ can be taken arbitrarily close to $\cos\delta$ from below. Any $0<H^2<s(\cos\delta-s)$ makes the comparison from the apex to that vertex strictly positive. The angular half-width of the chord inequality tends to $\arcsin(4\sin\phi/\cos\delta)$ whenever the inverse sine is in range.

* For $n\le12$, any such apex supplies the claimed example.
* For even $n\ge14$, take $\beta=\delta=0$. The midpoint grid is displaced by $\phi$ from both poles. The limiting half-width lies strictly between $4\phi$ and $5\phi$, giving four chords per pole. To verify the upper endpoint for every such $n$, start with $\sin(5\pi/14)>4\sin(\pi/14)$. The ratio $\sin(5x)/\sin x=1+2\cos(2x)+2\cos(4x)$ increases as $x$ decreases from $\pi/14$.
* For $n=15$, again take $\beta=0$. The near pole has four chords and the opposite pole has five, because the latter is itself a midpoint direction.
* For $n=13$ and odd $n\ge17$, set $\beta=\delta=\phi/2$. The directions on the combined grid have distances $\phi/2,3\phi/2,5\phi/2,\ldots$ on either side of $\beta$. The limiting sine threshold is $8\sin(\phi/2)$. At $n=13$ this is strictly below $\sin(11\phi/2)$, so ten suffice. Starting at $n=17$ it is strictly below $\sin(9\phi/2)$, so eight suffice. The latter inequality persists because $\sin(9x)/\sin x=1+2\sum_{j=1}^4\cos(2jx)$ increases as $x$ decreases from $\pi/34$.

The strict endpoint inequalities allow $s$ to stay strictly below $\cos\delta$ throughout. All five trigonometric comparisons used at sizes 13, 14, 15 and 17 have rational interval verifications below. The checker uses Machin's identity and alternating series with a signed remainder.

One explicit sharp example takes a regular 16-gon of radius one, $p=(31/32,0)$ and $H=1/8$. The comparison from the apex toward $(1,0,0)$ is positive because $(31/32)(1/32)>H^2$. Here $\rho=31/128$ and $\phi=\pi/16$. The chord inequality holds for the midpoint directions at distances $\phi$ and $3\phi$ from either pole and fails at $5\phi$ and $7\phi$. Indeed $\sin(3\phi)/\sin\phi<3<128/31$ and

$$
\sin(5\phi)/\sin\phi=1+2\cos(\pi/8)+2\cos(\pi/4)>21/5>128/31.
$$

The checker also reconstructs all 16 rim directions by rotation using rational enclosures for $\cos(\pi/8)$ and $\sin(\pi/8)$, then tests every incident comparison in the three-dimensional solid. Run it with standard Python and assertions enabled. [Exact thresholds and 16-sided example](check_regular_pyramid.py)

The irregular lattice pyramid with fourteen base sides realizes a unique unstable corner by using a base outside the centered cyclic class. [Coordinates and exact equilibrium counts](mono-unstable-lattice-pyramids.md)
