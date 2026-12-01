# How far from central symmetry must a Gömböcedron be?

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Research note awaiting external mathematical review.

**A 17-edge homogeneous convex polyhedron fitting between a centrally symmetric body and its 77.9% concentric copy cannot have the two equilibria required for the prize.** The two copies share their center, which can differ from the polyhedron's center of mass. The scale applies to lengths. The reference body may be a box, an ellipsoid or any other centrally symmetric convex body. The exclusion holds after every invertible affine transformation. It leaves the unrestricted 17-edge case open.

The proof gives two tests. Measured from the mass centroid, the ratio of opposite support distances in some direction must exceed **1.933**, improving the project's earlier **1.927**. Measured from a freely chosen center, a linear feasibility test detects the entire 77.9% family directly from the corners and supporting planes. [Earlier asymmetry theorem and checker](affine-symmetry-edge-bounds.md)

Stronger containment gives the following necessary edge counts. The table gives lower bounds, with no claim that they can be attained.

| Inner linear scale | Edge floor from one path | Edge floor using the earlier two-path theorem |
|---:|---:|---:|
| 5/6 | 20 | 22 |
| 90% | 32 | 42 |
| 95% | 66 | 92 |
| 99% | 328 | 552 |

For the construction search, a **98.13%** inner scale already requires **at least 280 edges**. A **98.2%** inner scale requires **at least 292**. Neither family can improve the project's verified 278-edge example. These follow by inserting the rational bound $t^{-2}+t^{-1}-1$ proved below into the published two-path calculation. For example, $t=491/500$ gives $s\le254419/241081$ and requires at least 147 corners and 147 faces. [Two-path theorem](affine-symmetry-edge-bounds.md) · [Earlier exact implementation](asymmetry_edge_floor.py)

## An affine test at each proposed equilibrium

Center the polyhedron at its homogeneous volume centroid and denote it by $P$. Write its corners as $x_i$ and its facet inequalities as $q_j\cdot x\le1$. Define $B(k)=\sec^k(\pi/k)$. The following tests apply separately.

* If corner $i$ is the only unstable corner, then $\max_j(-q_j\cdot x_i)\ge B(V)$, where $V$ is the number of corners.
* If facet $j$ is the only stable face, then $\max_i(-q_j\cdot x_i)\ge B(F)$, where $F$ is the number of faces.

For a proposed resting face in a nine-face solid, the second quantity is the distance from the center of mass to the opposite parallel supporting plane divided by the distance to the face. It must exceed $7/4$. Equivalently, the center of mass must lie less than $4/11$ of the total width from that face. The measurements $q_j\cdot x_i$ are invariant under simultaneous $x_i\mapsto Ax_i,\ q_j\mapsto A^{-\mathsf T}q_j$. Thus a failed individual test excludes the marked face or corner in the entire affine family of the given solid.

For the first assertion let $p=x_i$ and set $b=\max_j(-q_j\cdot p)>0$. The point $-p/b$ lies on the boundary of $P$. Starting there, take a path of increasing endpoint radii to $p$. If the starting point is not a vertex, it is a convex combination of vertices, so some vertex $w$ has $x\cdot w\ge |x|^2$. At every vertex other than $p$, the absence of strict instability gives an incident edge leading to another such $w$. Each nonzero step increases the endpoint radius strictly. The endpoint vertices are distinct and the path uses at most $V$ segments.

For a step turning through angle $\theta$, the endpoint radius grows by a factor at least $\sec\theta$. The path connects opposite directions, so its total angular turn is at least $\pi$. Padding with zero angles to $V$ terms and applying convexity of $\log\sec$ gives $b\ge B(V)$. Apply the same argument to the polar of $P$ about the same origin. A stable face of $P$ corresponds to an unstable corner of its polar, whose corners are the $q_j$. This proves the second assertion. The argument refines the starting point of a previous angular path bound. [Earlier path proof](nine-vertex-roundness.md) · [Proof of the stable-face polarity correspondence](affine-spectral-covariance.md)

The centered asymmetry $s(P)=\inf\{s>0:-P\subseteq sP\}$ is exactly $\max_{i,j}(-q_j\cdot x_i)$, by testing the facet inequalities at every reflected vertex. In particular, $s(P)\ge\max(B(V),B(F))$ whenever both equilibria are unique.

## Controlling the center of mass when the symmetry center is unknown

Let $K=-K$ be a full-dimensional compact convex body in three dimensions and $tK\subseteq P\subseteq K$, with $1/2\le t\le1$. Let $z$ be the centroid of $P$. We claim that $z\in(1-t)K$.

Normalize an arbitrary linear functional $y$ to have maximum one on $K$, and put $\delta=1-t$. The integral of $y$ over $tK$ vanishes by symmetry. On the remaining region, discard the negative part of $y-\delta$, then enlarge that region to the shell $K\setminus tK$. Scaling the inner integral gives

$$
\int_P(y-\delta)\le-\delta\,t^3|K|
 +\int_K \big[(y-\delta)_+-t^3(ty-\delta)_+\big].
$$

For a uniform point of $K$, $y$ has an even density decreasing weakly on $[0,1]$. Indeed the square root of its section-area density is concave there by the planar Brunn–Minkowski inequality, and symmetry puts a maximum at zero. It follows that $\Pr(|y|\le a)\ge a$ for $0\le a\le1$, by comparing the average density on $[0,a]$ with that on $[0,1]$.

The bracket vanishes for $y\le0$ and is increasing weakly on $[0,1]$. Its expectation on $K$ is therefore at most its expectation for a uniform scalar on $[-1,1]$. Since $0\le\delta\le t$, that expectation is

$$
\frac{(1-\delta)^2-t^4(1-\delta/t)^2}{4}=\delta t^3 .
$$

Thus $y(z)\le\delta$ for every normalized functional, proving the claim. For $t>1/2$, symmetry and convexity now give

$$
(2t-1)K\subseteq P-z\subseteq(2-t)K,\qquad
s(P-z)\le\frac{2-t}{2t-1}.
$$

There is a stronger estimate. Write $b=\max_P y>0$. Intersect both $P$ and $K$ with $|y|\le b$. The resulting pair $P',K'$ still satisfies $tK'\subseteq P'\subseteq K'$, with $K'$ centrally symmetric. Only points with $y<-b$ could have been removed from $P$, so the projected centroid of $P$ is at most that of $P'$. Applying the preceding result to the new pair gives $y(z)\le(1-t)b$.

Write $a=-\min_P y$. From $P\subseteq K$ and $tK\subseteq P$ we have $a/b\le1/t$. The ratio of the negative to positive support distances measured from $z$ is therefore bounded by

$$
\frac{a+y(z)}{b-y(z)}
\le \frac{a+(1-t)b}{tb}
\le t^{-2}+t^{-1}-1 .
$$

This holds in every direction. At $t=5/6$ the upper bound is $41/25<B(10)$. The function $B(k)$ decreases with $k$, by convexity of $\log\sec$ and its value zero at zero. Both $V$ and $F$ must be at least eleven. Euler's formula then gives $E=V+F-2\ge20$. The same argument gives the other single-path table entries.

## A stronger joint bound for seventeen edges

Let $\kappa=R/r$ be the ratio of the farthest corner radius to the nearest face distance. Suppose the centered asymmetry is at most $s=1933/1000$. Then both $P$ and its polar $Q$ contain their own reflections divided by $s$. At 17 edges the existing size bounds give nine corners on one side and ten on the other. Interchange $P,Q$ if necessary so that the first has nine corners. Let $a,q$ be their respective farthest corners, with $|a|=R$ and $|q|=1/r$. Construct uphill paths from $-a/s$ to $a$ and from $-q/s$ to $q$, as in the individual test. [Prior size and path bounds](affine-symmetry-edge-bounds.md)

The first path must use exactly eight distinct vertex endpoints. At most seven would imply $s\ge B(7)>1.933$. If all nine are used, choose an equator direction $u$ visited at a point $p$ of the first path. Since $-p/s$ belongs to the same body and $|p|\ge R/s$, some vertex has direction $w$ with $u\cdot w\le-1/s^2$. Both $w$ and $u$ are visited. The total path length on the unit sphere is at least $\pi+2\arcsin(1/s^2)$: their mutual distance is at least $\pi/2+\arcsin(1/s^2)$, and $w$ is at least $\arcsin(1/s^2)$ from either pole, while $u$ is on the equator. Jensen's inequality contradicts this length with nine steps. The checker uses $\arcsin t\ge t$. These two cases follow the earlier 1.927 argument.

We now prove $\kappa<569/100$. Assume the opposite. The direction curves of the paths each join antipodes. Their projections to the real projective plane must intersect, since two nontrivial loops there have intersection number one modulo two. Let $x\in P$ and $y\in Q$ be the corresponding points. Their directions agree or are opposite. Agreement would give $x\cdot y=|x||y|\ge\kappa/s^2>1$, violating polarity. With opposite directions, $-x/s\in P$ gives $|x||y|\le s$. [Projective paths](seventeen-edge-radius.md)

Write $\theta=\angle(-a,x)$, $\phi=\angle(-q,y)$, and $A=\theta+\phi$. From $a\cdot y\le1$, $x\cdot q\le1$ and the lower bounds on both radii, $\theta,\phi\ge\arccos(s/\kappa)$. The product of the radial gains along the two path prefixes is $H=s^2|x||y|/\kappa\le s^3/\kappa$. Over the two complete paths the product is exactly $s^2$.

The first path has eight vertex endpoints and the other has at most ten. If their portions up to the crossing have $n$ segments together, the portions after the crossing have at most $20-n$. Cutting an existing segment at the intersection adds at most one segment on each path. The step inequality holds separately on both pieces since the squared radius along the original straight step has nonnegative derivative throughout. The prefix curves turn through a total of at least $A$; the remaining curves must turn through at least $2\pi-A$ to reach the two endpoints. Thus two necessary inequalities are

$$
\sec^n(A/n)\le s^3/\kappa,\qquad
\sec^n(A/n)\,\sec^{20-n}\big((2\pi-A)/(20-n)\big)\le s^2 .
$$

An average angle at least $\pi/2$ is immediately impossible. The inequality $\cos(61/50)>s/(569/100)$ forces $A>2.44$, and $\sec^{18}(3/18)>s^3/(569/100)$ gives $A<3$. For each integer $1\le n\le18$, divide this range into intervals of length $1/200$. Use the left endpoint to lower-bound the prefix turn, and $6.28318$ minus the right endpoint to lower-bound the suffix turn. The checker proves at least one strict contradiction on every interval using rational arithmetic. This proves $\kappa<569/100$ under the proposed asymmetry bound.

Exactly one vertex on the nine-corner side is missing from the first path. Choose a plane through it, the root and the origin, choosing any such plane if they are collinear. The centered inball forces two vertices on opposite sides of this plane at absolute latitude at least $\arcsin(1/\kappa)$. The path visits both. Its endpoints lie in the plane, and between the two visits the path crosses that plane. Applying the earlier spherical latitude estimate on each side of the crossing, then Jensen at eight steps, gives

$$
s\ge\left(\frac{2}{1+\sqrt{(1-\kappa^{-2})/2}}\right)^4
>\left(\frac{2}{1+0.69611}\right)^4>1.933.
$$

This contradiction completes the centered bound. The improvement over 1.927 comes from constraining the unused portions of both paths beyond their intersection. For $t=779/1000$, the new containment bound gives $t^{-2}+t^{-1}-1<1.933$, proving the 77.9% exclusion. [Proof of the latitude estimate and its use in the eight-step case](affine-symmetry-edge-bounds.md)

## Screening a whole affine family with one linear feasibility test

The 77.9% exclusion can be tested without knowing the mass centroid or guessing a symmetric reference body. Given the corners $v_i$ and the facet inequalities $n_j\cdot x\le h_j$ in any coordinates, compute the facet widths in these units as $w_j=h_j-\min_i n_j\cdot v_i$. Look for a single point $c$ satisfying

$$
n_j\cdot c+\frac{779}{1779}w_j\le h_j\quad\text{for every facet }j.
$$

Such a point rules out every affine image of a 17-edge candidate. In fact, for $t=779/1000$ these inequalities say precisely that $(1+t)c-tv_i\in P$ at every vertex. Thus $-t(P-c)\subseteq P-c$. Taking $K=\operatorname{conv}((P-c)\cup(c-P))$ gives $tK\subseteq P-c\subseteq K$. Conversely any such symmetric enclosure around $c$ implies the linear inequalities. In the conventional notation where Minkowski asymmetry is minimized over all centers, the resulting lower bound is strictly greater than $1000/779$. Both the optimized-center bound and the $1.933$ bound about the actual centroid are necessary conditions.

## A 17-edge example inside the excluded family

Start with the cube $[-12,12]^3$. Replace $(12,12,12)$ by the three permutations of $(9,12,12)$, and replace $(-12,-12,-12)$ by $(-12,-11,-23/2)$. The convex hull has ten vertices, seventeen edges and nine faces. It contains $[-10,10]^3$, so no invertible affine image of this example can qualify. Its odd number of faces already rules out exact central symmetry.

Run **python -B -S check_centered_asymmetry.py**. The standard-library checker proves the single-path table thresholds and all crossing inequalities using rational enclosures for cosine, reconstructs the supporting planes and edges of the example and verifies both containments. The earlier size and latitude results are linked above. [Exact checker](check_centered_asymmetry.py)

When running from this repository, add **--two-path** to replay the stronger edge floors with the earlier proof modules.

To screen a specific realization, pass a JSON file as an additional argument. Give all corners as triples in the array named **vertices**, and all facet inequalities as rows $[a,b,c,h]$ in **planes**, meaning $ax+by+cz\le h$. Integers, decimal numbers and fraction strings are accepted. The program uses exact arithmetic and returns a certifying center whenever the test applies. A failed screening condition leaves that realization undecided by this test.
