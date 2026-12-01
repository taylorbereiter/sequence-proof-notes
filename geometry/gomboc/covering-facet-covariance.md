# A sharp covariance bound for two intersecting faces that cover all corners

Research directed by Taylor Bereiter, with proof development and exact examples by OpenAI Codex. December 2026. External mathematical review is pending.

Let $P$ be a three-dimensional convex polytope with uniform volume measure. Suppose two distinct facets $F,G$ share a vertex and every vertex of $P$ lies in $F\cup G$. Choose a uniformly random point $X$ inside the solid. If $U(X)$ and $V(X)$ are its respective distances to the planes of $F$ and $G$, then

$$
\mathbb E[UV]\ \le\ \frac45\,\mathbb E[U]\,\mathbb E[V].
$$

The constant is attained by any two facets of a tetrahedron. The same bound holds for any positive multiples of the two distances. In particular, put the volume centroid at zero, write $q_F\cdot x=1$ and $q_G\cdot x=1$ for the supporting planes, and denote the volume covariance matrix by $\Sigma=\mathbb E[XX^\mathsf T]$. Taking $U=1-q_F\cdot X$ and $V=1-q_G\cdot X$ gives the affine-invariant inequality

$$
q_F^\mathsf T\Sigma q_G\ \le\ -\frac15.
$$

### A covariance inequality on the line

Let $X$ have density proportional to $e^{-\phi(x)}$ on the real line, with $\phi$ smooth and strictly convex. Put $p=\phi'(X)$. For convex functions $A,B$ of one variable,

$$
\operatorname{Cov}(A(p),B(p))
\ \le\ \mathbb E[\phi''(X) A'(p)B'(p)].
\tag{1}
$$

We will use (1) for smooth potentials that agree with quadratics outside a compact interval on each side, and for functions of at most quadratic growth with derivatives of at most linear growth. This ensures that all integrations by parts below have vanishing boundary terms.

Integration by parts gives $\mathbb Ep=0$ and $\mathbb E[pH(p)]=\mathbb E[\phi''(X)H'(p)]$. Hence the difference of the right and left sides in (1) vanishes whenever either argument is affine. For thresholds $a\le b$ take $A(p)=(p-a)_+$ and $B(p)=(p-b)_+$. Then $A'B'=\mathbf1_{\{p>b\}}$ almost everywhere and $AB=(p-a)B$. Integration by parts shows that the difference in (1) is exactly

$$
\big(a+\mathbb E(p-a)_+\big)\mathbb E(p-b)_+
=\mathbb E(a-p)_+\,\mathbb E(p-b)_+\ \ge 0.
$$

Any piecewise linear convex function is an affine function plus a nonnegative sum of these hinges. More generally, integrate the hinges against the nonnegative second derivative measure on a bounded interval, extending the convex function by its tangent lines outside that interval. Piecewise linear approximation gives (1) for these extensions. Let the interval increase to the line. The stated growth conditions and the quadratic tails justify the limit for both sides.

### Weighted areas of planar epigraphs

Let $K,L$ be closed planar convex polyhedral epigraphs, written $\{(x,y):y\ge f(x)\}$ and $\{(x,y):y\ge g(x)\}$. The lower functions are allowed to take the value $+\infty$ outside their domains. Write

$$
Z(s,t)=\int_{sK+tL}e^{-y}\,dx\,dy,\qquad s,t>0,
$$

where $sK+tL$ consists of all sums $sk+tl$. We claim, whenever these weighted areas are finite, that for $s_1<s_2$ and $t_1<t_2$,

$$
Z(s_1,t_1)Z(s_2,t_2)\ \le\ Z(s_1,t_2)Z(s_2,t_1).
\tag{2}
$$

Start with bounded horizontal domains. In terms of the convex conjugates $A=f^*, B=g^*$, where $f^*(p)=\sup_x(px-f(x))$, the lower boundary of $sK+tL$ is $\phi_{s,t}=(sA+tB)^*$. This follows by minimizing $sy_1+ty_2$ subject to $sx_1+tx_2=x$ and taking the conjugate. Integration first in $y$ gives $Z=\int_{\mathbb R}e^{-\phi_{s,t}(x)}dx$.

First smooth $A,B$ and add a positive quadratic as specified below. At fixed $x$ the maximizing $p$ is unique, $p=\phi_{s,t}'(x)$ and $x=sA'(p)+tB'(p)$. Differentiating gives $\partial_s\phi_{s,t}=-A(p)$ and $\partial_t p=-\phi_{s,t}'' B'(p)$. With expectations under $e^{-\phi_{s,t}}/Z$, this yields

$$
\partial_{st}\log Z
=\operatorname{Cov}(A(p),B(p))-
   \mathbb E[\phi_{s,t}'' A'(p)B'(p)]\ \le\ 0
$$

by (1). Integration on a rectangle proves (2) for the smooth functions.

For the limit, the original $A,B$ are Lipschitz and piecewise linear with affine tails. Convolve each with a smooth probability density supported in $[-1/n,1/n]$, and add $p^2/(2n)$. The smoothed conjugates and their resulting potentials have quadratic tails and strictly positive second derivatives. At any fixed $s,t>0$, convolution changes $sA+tB$ by at most a constant times $1/n$. Consequently the resulting lower potential differs by at most that amount from

$$
\inf_z\left(\phi_{s,t}(z)+\frac{n(x-z)^2}{2(s+t)}\right).
$$

These infima increase to $\phi_{s,t}(x)$, including where it is infinite, by closedness and the bounded domain. Their exponentials are bounded by a constant times $\exp[-\mathrm{dist}(x,I)^2/(2(s+t))]$, where $I$ is the compact horizontal domain of $sK+tL$. Dominated convergence proves (2). For unbounded horizontal domains, intersect both epigraphs with $|x|\le N$. Their Minkowski sums increase to the full sum since each individual decomposition has finite coordinates. Monotone convergence again preserves (2).

### Applying the area inequality to the solid

Form the four-dimensional cone $C=\{(r x,r):x\in P,\ r\ge0\}$. Denote its last coordinate by $h$ and extend the two affine slacks to linear functions $u,v$ on $C$. For the probability measure proportional to $e^{-h}$ on $C$, a point has the form $(RX,R)$ with $X$ uniform on $P$ and $R$ independent with density $r^3e^{-r}/6$. In particular $\mathbb ER=4$ and $\mathbb ER^2=20$. It remains to show that $\operatorname{Cov}_C(u,v)\le0$.

Use $s=u,t=v$ as the first two linear coordinates. The ray over a shared vertex lies in the two-dimensional kernel of $(u,v)$ and has positive $h$. Take its generator, normalized to $h=1$, as the vertical direction in that kernel. Take the horizontal direction in the kernel to have $h=0$. After choosing the two other basis vectors, the energy is $h=a s+b t+y$ and Lebesgue measure is a constant multiple of $ds\,dt\,dx\,dy$.

Every extreme ray of $C$ has either $u=0$ or $v=0$. It follows that at $s,t>0$ the set of possible $(x,y)$ is exactly $sK+tL$, where $K,L$ are the fibers at $(1,0),(0,1)$. Indeed, group the ray generators of a conic combination according to its two nonzero coordinates. A generator with both coordinates zero can be included in either group. Both fibers are planar epigraphs because the vertical direction is a common recession ray. Every nonzero recession direction has strictly positive $h$, so their vertical sections are bounded below when nonempty, and all required weighted areas are finite.

The joint density of $s,t$ is therefore a constant times $e^{-as-bt}Z(s,t)$. The two separate exponentials preserve (2). For two independent copies, expand $\operatorname{Cov}(s,t)=\tfrac12\mathbb E[(s-s')(t-t')]$, and pair points with their $t$ coordinates exchanged. On $s>s'$ and $t>t'$ the resulting integrand has the sign of the density product at $(s,t),(s',t')$ minus the product at $(s,t'),(s',t)$. Inequality (2) makes this nonpositive. Finally,

$$
0\ge\operatorname{Cov}_C(u,v)=20\,\mathbb E[UV]-16\,\mathbb E[U]\,\mathbb E[V].
$$

In a tetrahedron each face slack is a multiple of a barycentric coordinate. Distinct barycentric coordinates have means $1/4$ and joint mean $1/20$, which proves sharpness.

### The angle between the two supporting planes

The Pearson correlation between the two heights is at most $-1/3$. Indeed, for either nonnegative height function $U$ on a three-dimensional convex body, Berwald's inequality with exponents one and two gives $\sqrt{10\,\mathbb E U^2}\le4\,\mathbb EU$. Hence $\mathrm{Var}(U)\le3(\mathbb EU)^2/5$. Apply this separately to the two heights and use their negative covariance bound above. After an affine change of coordinates that makes the volume covariance the identity, the outward normals thus form an angle of at least $\arccos(-1/3)$, about $109.47^\circ$. A regular tetrahedron attains equality. [Berwald's inequality, theorem 2.3](https://doi.org/10.4153/s0008414x25101624)

For a uniform solid with one stable and one unstable equilibrium, the ratio of the largest and smallest standard deviations along its principal axes is at most nine. Under an invertible linear map of condition number $k$, a pair of directions making angle $\theta$ can make angle at most $2\arctan(k\tan(\theta/2))$ in the image. To see this, restrict the map to their span and use its two singular directions. The angular derivative on the unit circle is $\alpha\beta/(\alpha^2\cos^2 t+\beta^2\sin^2 t)$, with $\alpha\ge\beta>0$. Its integral over an interval of length $\theta$ is largest when the interval is centered on the minor axis. The resulting integral is $2\arctan((\alpha/\beta)\tan(\theta/2))$, and $\alpha/\beta\le k$. [Principal-axis ratio bound](affine-spectral-covariance.md)

Apply this to the physical normals with the map $\Sigma^{1/2}$. Their transformed half-angle has tangent at least $\sqrt2$. The actual angle between the outward normals therefore satisfies

$$
\theta\ \ge\ 2\arctan(\sqrt2/9),\qquad
\frac{q_F\cdot q_G}{|q_F|\,|q_G|}\ \le\ \frac{79}{83}.
$$

There is an absolute separation as well. Normalize the physical inradius at the centroid to one, and let $q_0$ be the polar vector of a nearest face, so $|q_0|=1$. The variance bound gives $\lambda_{\min}(\Sigma)\le q_0^\mathsf T\Sigma q_0\le3/5$, hence $\lambda_{\max}(\Sigma)\le243/5$. For any $a,b\ge0$, positive semidefiniteness bounds the sum of the two variance terms $a^2 q_F^\mathsf T\Sigma q_F+b^2 q_G^\mathsf T\Sigma q_G$ below by $2ab/5$. Expanding the squared covariance norm of $a q_F-b q_G$ gives

$$
|a q_F-b q_G|^2\ \ge\ \frac{4ab}{243}.
$$

### Seventeen-edge application

In the seventeen-edge catalog, fourteen layouts under consideration have a pentagon and a hexagon meeting at one vertex and containing all ten corners between them. The same covariance inequality applies to every uniform realization of each of those layouts, irrespective of where its stable face and unstable vertex lie. It supplies one linear inequality on the physical covariance pair in each layout. A complete layout exclusion requires a further contradiction.

Run **python -B -S check_covering_facet_covariance.py** for sharp and strict examples. Supply **seventeen-edge-affine-peak-atlas.zip** as an argument to reproduce the list of fourteen layouts and their exact moment checks. The proof above applies to other face sizes and edge counts as well. [Exact checker](check_covering_facet_covariance.py) · [Frozen coordinate atlas](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-affine-peak-atlas.zip)
