# How central symmetry restricts the number of edges in a polyhedral Gömböc

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Project preprint, pending external mathematical review.

The [standalone proof and checker archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-affine-symmetry-edge-bounds.zip) includes all Python dependencies as source. Extract it and run `python -B -S asymmetry_edge_floor.py` with standard Python 3.10 or later and assertions enabled.

Reflect a homogeneous convex polyhedron through its center of mass. Let $s$ be the smallest factor by which the original body must be enlarged about that center to contain the reflection. With the center as origin and $P$ the body, this means $-P\subseteq sP$. A centrally symmetric body has $s=1$. Every invertible affine transformation preserves $s$, since the centroid transforms with the body.

**Theorem.** Every full-dimensional convex polyhedron with one strictly stable facet and one strictly unstable vertex about an interior reference point satisfies the following bounds, using reflection through that point. In the prize problem the reference point is the volume centroid. The vertex bound also holds for the number of facets.

| Upper bound on $s$ | Minimum vertices | Minimum edges |
|---:|---:|---:|
| 1.01 | 885 | 1,768 |
| 1.035 | 240 | 478 |
| 1.040900 | 203 | 404 |
| 1.0446 | 186 | 370 |
| 1.051448 | 159 | 316 |
| 1.0533 | 153 | 304 |
| 1.0537 | 152 | 302 |
| 1.055 | 148 | 294 |
| 1.057 | 143 | 284 |
| 1.0575 | 141 | 280 |
| 1.06 | 135 | 268 |
| 1.07 | 114 | 226 |
| 1.10 | 78 | 154 |

**Construction consequence.** Every qualifying polyhedron with at most 278 edges has $s>1.0575$. For a rational polyhedron at its volume centroid this is an exact test using its vertices $v$ and its facet equations $q\cdot x\le1$. The required dilation is $s=\max_{v,q}(-v\cdot q)$. Rejecting one coordinate set by this test rejects its entire affine orbit.

The project's smooth quartic has centered outer-to-inner radius ratio below 1.0446. Two Fourier-phase bodies based on Sloan's construction have ratio $(11/9)^{1/4}<1.051448$ at their volume centroids. The ratio bounds $s$ from above. The same strict upper bounds on $s$ therefore hold for every sufficiently close convex approximation. Indeed, the volume centroid varies continuously under Hausdorff convergence to a full-dimensional convex body, the centered support functions converge uniformly, and their denominators stay uniformly positive in the formula $s=\max_u h(-u)/h(u)$. Any qualifying affine image of any such approximation needs **at least 370 edges** for the quartic or **at least 316 edges** for either Fourier example. The affine transformation may depend on the approximation and may be arbitrarily ill-conditioned. [Quartic and its radius estimate](nine-vertex-roundness.md) · [Fourier parameter and exact centering](choosing-smaller-solids.md) · [Couey, Section 6.2](https://arxiv.org/html/2604.17120v3#S6.SS2)

**The same exclusion holds across a continuous family.** Write $z=\cos\theta$, $t=(3\pi/2)(z-z^3/3)$, and take any continuous phase $A(t)$ for which $e^{iA(t+2\pi/k)}=e^{2\pi i/k}e^{iA(t)}$ for some integer $k\ge2$. For every convex instance of the body with
$$
 \rho(\theta,\phi)^4=1+4\beta\sin\theta\cos(\phi-A(t)),\qquad |\beta|\le0.0278 ,
$$
every qualifying affine image of a sufficiently close convex polyhedral approximation has **at least 280 edges**. The vertical first moment is zero by azimuthal integration. The complex horizontal moment is proportional to $\beta\int_{-\pi}^{\pi}e^{iA(t)}\,dt=0$, since the integrals over $k$ consecutive subintervals differ by the $k$-th roots of unity. Here $dt=(3\pi/2)(1-z^2)\,dz$, which cancels the horizontal moment's weight. Thus the origin is the uniform centroid. The largest and smallest radii occur at opposite points of the equator. Hence $s=K=[(1+4|\beta|)/(1-4|\beta|)]^{1/4}<1.0575$. At $\beta=0.020$ this gives $s=(27/23)^{1/4}<1.040900$, so the corresponding $k=3$ example in Couey's table needs **at least 404 edges** under the same approximation and transformation rules. These necessary conditions do not require an assumption about the equilibrium counts of the limiting smooth body. [Couey, Table 5](https://arxiv.org/html/2604.17120v3#S6.SS2)

Couey's $k=1$ Phase-1 example has a displaced center of mass. The earlier exact estimate gives displacement below 0.00271. Throughout the larger parameter rectangle $0\le a\le1/4,\ 0<\beta\le0.023149$, that proof gives displacement $d\le(\beta/8)/(1-2\beta^2/3)$. The uncentered radii lie between 0.976 and 1.022387 throughout. Thus the centered ratio is at most $(1.022387+d)/(0.976-d)$. This is below 1.0533 for the published example and below 1.0537 for the whole rectangle. Qualifying affine images of sufficiently close convex approximations require **at least 304 and 302 edges**, respectively. [True volume centroid and parameter proof](fourier-phase-centroid.md)

**Interpreting the tolerance.** For the support function $h$ of the centered solid,
$$
 \max_u \frac{|h(u)-h(-u)|}{h(u)+h(-u)}=\frac{s-1}{s+1}.
$$
This is the smallest $\eta$ for which $(1-\eta)B\subseteq P\subseteq(1+\eta)B$ for some convex $B=-B$. Any such sandwich gives $s\le(1+\eta)/(1-\eta)$, and $B=(P-P)/2$ attains equality since $h_B(u)=(h(u)+h(-u))/2$. Thus at 17 edges the required tolerance exceeds **31.67%**, by the result below. For every qualifying body at or below 278 edges it exceeds **2.79%**. A related estimate quantifies proximity to a particular design $K_0$. Translate both centers of mass to zero. If their Hausdorff distance is at most $\epsilon$ times the centered inradius of $K_0$, then $(1-\epsilon)K_0\subseteq P\subseteq(1+\epsilon)K_0$, giving $s(P)\le s(K_0)(1+\epsilon)/(1-\epsilon)$. The 280-edge floor therefore holds even after arbitrary affine deformation when $\epsilon\le0.0061$ for the quartic or $\epsilon\le0.00286$ for either $\beta=1/40$ example.

## Why asymmetry bounds the radial budget

Write $R,r$ for the outer and inner concentric radii and $K=R/r$. The polar $Q=P^\circ$ has the same $s$ and $K$. A stable facet of $P$ corresponds to an unstable vertex of $Q$. Write $a$ for the farthest vertex of $P$, so $|a|=R$. Start at $-a/s\in P$. From the starting point $x$, choose a vertex $y$ with $x\cdot y\ge |x|^2$, which exists by convex combination. If the start is a vertex it can be its own initial assignment. At every vertex other than $a$ the same inequality holds for some different vertex, since otherwise it would be strictly unstable. Choose one parent per such vertex. Every nonconstant move strictly increases the endpoint radius and has nondecreasing radius along the entire segment, so the path ends at $a$. The same construction in $Q$ ends at its unique farthest vertex of radius $1/r$.

Both direction paths on the sphere join antipodes. In the real projective plane they give loops representing the nonzero class in mod-two first homology. This class has self-intersection number one, so the loops meet. For the corresponding physical points $x\in P,y\in Q$ we have $|x||y|=|x\cdot y|\le s$, by $x,-x/s\in P$. On the other hand $|x||y|\ge K/s^2$, by monotonicity of both paths. Hence $K\le s^3$. The earlier project proof used the fixed factor three available at a uniform centroid. The present bound keeps the body's own asymmetry. [Earlier projective-plane argument](fan-volume.tex) · [Vertex-shadow method of Bozóki, Domokos, Papp and Regős](https://arxiv.org/abs/2401.17906)

## Two paths with separate radial budgets

Let $s\le b$ for a tabulated rational $b>1$, set $S=\log b$ and $k=b^3$. Normalize the actual inner radius to one. The cap $\{u\in S^2:u\cdot x\ge1\}$ of each vertex $x$ has area $1-1/|x|$ in units of $2\pi$, and together the caps cover the sphere of area two. The root cap contributes at most $1-1/k$. Given its parent's cap, every other cap adds at most the known one-step upper bound $D(k)$. [Derivation and rational enclosure for $D(k)$](sharp-cap-increment.md)

Start the first route at $-a/b$ and count its $n$ successive vertex endpoints, including its first assignment. They are distinct. Each step turns through an angle $\theta$ with $\theta^2\le 2\log(|y|/|x|)$, by the shadow inequality and $-\log\cos\theta\ge\theta^2/2$. This remains true on partial segments because the radial derivative stays nonnegative. The first path joins antipodes and has total angular length $L$ satisfying
$$
 \pi\le L\le\sqrt{2nS},\qquad n\ge\lceil\pi^2/(2S)\rceil .
$$
Take an actual point $p$ on that path whose direction $u$ is perpendicular to $a$. Its prefix turned through at least $\pi/2$, hence $\log(|p|/(R/b))\ge\pi^2/(8n)$.

The second route starts at $-p/b\in P$ and follows the same parents until it first hits a retained vertex. Let $h$ count its vertex endpoints including that hit. The starting direction $-u$ is at least $d=\max(0,\pi-L/2)$ from the entire first direction path. To see this, take any first-path direction $w$ at distance $t$ from $-u$. The portion joining $u$ and $w$ has length at least $\pi-t$. The legs on its two sides together have length at least $\pi/2+(\pi/2-t)$, since the endpoints of the whole path are opposite poles and $u$ is on their equator. This gives $L\ge2\pi-2t$, in either travel order. It follows that
$$
 h\ \ge\ \max\!\left(1,\left\lceil
 \frac{(\pi-\sqrt{2nS}/2)_+^2}{2(2S-\pi^2/(8n))}
 \right\rceil\right).
$$
The denominator uses the second route's maximum log growth $\log(Rb/|p|)$. For the table we tighten it by splitting the first path at $p$. If the prefix has $i$ steps, the suffix has at most $n+1-i$ since the split can divide one segment. Both portions turn through at least $\pi/2$. With $A=\pi^2/8$ this forces $A/i+A/(n+1-i)\le S$. Taking the largest permissible $i_*$, the second route has log growth at most $\ell=2S-A/i_*$. The table therefore uses $2\ell$ in the denominator. The routes together require at least $n+h-1$ distinct vertices. They retain $n-1$ and $h-1$ disjoint sets of vertex-to-vertex tree edges.

## How much area the retained edges add

A child cap of angular radius $\delta$, moved through an angle $\theta$ to its parent's direction, sweeps at most $\theta\sin\delta/\pi$ extra normalized area. Indeed, sweeping a fixed cap on a great-circle arc adds a strip of ordinary area $2\theta\sin\delta$. The parent cap is at least as large as the child. For a route with $m$ retained edges and log growth at most $jS$, Cauchy–Schwarz therefore bounds the total added area by $\sqrt{mJ_j}/\pi$, where
$$
 J_j=2jS-\frac{b^{2j}-1}{k^2},\qquad j=1,2 .
$$
In detail, write $t=\log |x|$ on the retained vertex chain. Here $0\le t\le\log k$, $\sin^2\delta=1-e^{-2t}$, and the sum of $\theta^2\sin^2\delta$ is at most the integral of $2(1-e^{-2t})$ over the chain's interval of log radii, by left-endpoint sums. Its length is at most $jS$, even for the second route stopped before the root. The integrand is increasing and $jS\le\log k$. Moving the interval to the right end and extending it gives the displayed $J_j$. Virtual starting points carry no vertex caps. [Cap sweep proof](routing-spherical-directions.md)

For the second route the same integral, evaluated on the shorter interval of length $\ell$, gives the sharper $J_2=2\ell-(e^{2\ell}-1)/k^2$ used for the table. This expression increases up to $\ell=\log k$. The checker verifies this domain for its upper enclosure and uses the positive Taylor terms through degree six as a lower bound on $e^{2\ell}-1$.

Let $B_j(m)=\max(0,mD(k)-\sqrt{mJ_j}/\pi)$. The positive part is nondecreasing in $m$. Inserting caps parent-first gives the necessary inequality
$$
 2\ \le\ 1-1/k+(V-1)D(k)-B_1(n-1)-B_2(h-1).
$$
Here $D(k)$ may be any rigorous upper bound on the actual single-edge addition. For each integer $n$ the verifier takes the greater of the resulting vertex lower bound and $n+h-1$, using the lower bound just proved for $h$. It then minimizes over $n$. Once $n$ reaches an already achieved value of this relaxed minimum, all subsequent $n$ have lower bound at least $n$. Repeating for the polar gives the same minimum for $F$, and Euler gives $E=V+F-2$. All the table entries can be replayed from this directory using standard Python with assertions enabled. [Exact checker](asymmetry_edge_floor.py)

## A seventeen-edge candidate needs $s>1.927$

At seventeen edges the project bounds give nine and ten vertices for the solid and its polar, in some order. Relabel them so that the nine-vertex side comes first. Suppose $s\le S_0=1927/1000$. Start at its point $-a/s$ as in the first proof, with $n\le9$ distinct vertex endpoints. The Jensen bound $s\ge\sec^n(L/n)$ follows from $|x|/|y|\le\cos\theta$ on each step and concavity of log cosine. Padding with zero turns permits the use of a larger step count. [Prior size bounds](bounds.pdf) · [Face bound](face-nine.pdf)

For $n\le7$ the angle $L\ge\pi$ already contradicts $s\le S_0$. If $n=9$ this path visits every vertex. At its equator point $p$ with unit direction $u$, the inclusion $-p/s\in P$ gives a vertex whose unit direction $w$ satisfies $u\cdot w\le-1/s^2$, since $|p|\ge R/s$. Both directions are visited. The arc between them is at least $\pi/2+\arcsin(1/s^2)$. Either pole is at least $\arcsin(1/s^2)$ from $w$, and both poles are at distance $\pi/2$ from $u$. Thus $L\ge\pi+2\arcsin(1/s^2)$, also a contradiction at nine steps.

For $n=8$ the same path may be used in the projective-plane argument, with at most ten steps on the other side. We claim $K<151/25$. Otherwise $K>s^2$, so the points at the crossing point in opposite directions because their norm product is at least $K/s^2>1$. If $\theta,\phi$ are their angles from their respective starting directions then the two support inequalities $a\cdot y\le1,\ x\cdot q\le1$, where $q$ is the polar root, give $\cos\theta,\cos\phi\le s/K$. In particular $\theta,\phi>31/25$. Both path prefixes together have at most eighteen segments and turn through at least $\theta+\phi$ in total. Their combined radial growth is at least $\sec^{18}((2\cdot31/25)/18)$ by Jensen, and at most $s^3/K$ by the crossing argument. The rational inequalities in the checker contradict $K\ge151/25$.

Choose a plane through zero containing the root and the sole vertex outside the eight endpoints. In the directions of its two unit normals, the inscribed ball forces two vertices at absolute latitude at least $\beta=\arcsin(1/K)$, on opposite sides. Both are visited, since the omitted vertex lies in the plane. Between their visits the path crosses the plane. That crossing and the two endpoint poles give two equatorial endpoint distances $\alpha,\pi-\alpha$. A spherical arc joining equatorial points at distance $t$, via a point at absolute latitude at least $\beta$, has length at least $f(t)=2\arccos(\cos\beta\cos(t/2))$, with $f$ convex on $[0,\pi]$. The proof uses only spherical distances and is given in the earlier latitude estimate. Hence $L\ge f(\alpha)+f(\pi-\alpha)\ge 4\arccos(\sqrt{(1-K^{-2})/2})$. Jensen and the cosine half-angle identity give
$$
 s\ \ge\ \left(\frac{2}{1+\sqrt{(1-K^{-2})/2}}\right)^4\ >\ 1.927 ,
$$
using $K<151/25$. This finishes all three cases. The result restricts the realizations of every seventeen-edge layout. The project census counts exclusions of entire layouts separately. [Latitude estimate](nine-vertex-roundness.md) · [Exact scalar checks](asymmetry_edge_floor.py) · [Layout census](small-face-seventeen.md)
