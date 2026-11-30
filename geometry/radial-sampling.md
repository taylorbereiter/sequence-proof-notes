# One-point exchanges at a prescribed center on short runs of cardinalities

For a center $u$ in the unit square torus, an $n$-site circular selection takes the $n$ nearest lattice sites to $u$, resolving any last-shell tie arbitrarily. For such a selection let its best gain be the largest increase in the number of squares obtained by replacing one site by another lattice site, with zero permitted. Write $M_n(u)$ for the **minimum** of this best gain over all tied selections. Set $r_n=\sqrt{n/\pi}$, $\mathcal H=(\tfrac12\mathbb Z^2)/\mathbb Z^2$, and let $G(f,t)$ be the periodic tangent profile in the [tangent calculation](translated-disk-swap-gains.md),

$$
G(f,t)=\int_0^\infty \big[\lfloor f+t-x^2/2\rfloor-\lfloor f-t-x^2/2\rfloor-2t\big]\,dx.
$$

For every fixed $\delta>0$ and every sequence of integer windows $I=(N,N+H]$ with $N\to\infty$ and $H/\sqrt N\to\infty$,

$$
\sup_u \frac1H\#\left\{n\in I:\frac{M_n(u)}{\sqrt{r_n}}
<2\max_{j=1,2}|G(\{r_n\},u_j)|-\delta\right\}\longrightarrow 0. \tag{1}
$$

The supremum permits choosing a different center for each entire window. The center in a single count over $n$ is fixed. In particular, for $0<h\le1$ and $\kappa>0$,

$$
\limsup\ \sup_{\operatorname{dist}(u,\mathcal H)\ge\kappa}
\frac1H\#\{n\in I:M_n(u)\le h\sqrt{r_n}\}\ll h/\kappa .                 \tag{2}
$$

Consequently every fixed center outside $\mathcal H$ admits an improving exchange of size exceeding $\eta_n n^{1/4}$ for a density-one set of cardinalities whenever $\eta_n\to0$. The same conclusions hold on the indicated moving windows. The four half-periods are excluded from (2) because both components of their profile vanish identically.

## Sampling the radii at lattice sites

Put $R_n(u)$ equal to the distance of the $n$-th nearest site, keeping multiplicities. Fix distinct positive integers $j_1,\ldots,j_k$, write $u=(s,t)$ modulo the lattice, write $e(z)=\exp(2\pi i z)$, and put $a=\{R\}$. Consider the vector

$$
\left(a,\ \left\{\sqrt{2R}\sqrt{j_1+\{a+s\}}\right\},\ldots,
\left\{\sqrt{2R}\sqrt{j_k+\{a+s\}}\right\}\right).                   \tag{3}
$$

As $R$ runs over the distances $|p-u|$ in an interval of radii contained in $[T,2T]$ of length $L\to\infty$, with one sample per lattice site $p$, these vectors converge in distribution to Lebesgue probability on the product of $k+1$ circles. This holds along every such sequence, even when $u$ depends on the interval.

First, any fixed subinterval of fractional radii of length $b$ contains $2\pi m b+O(T^{2/3}+1)$ sites in the unit shell $m\le R<m+1$, uniformly in $u$ and $m\asymp T$. This follows by subtracting the uniform circle estimates at its endpoints; an open circle is handled by a limit of closed circles. In particular $a$ alone converges to uniform measure, uniformly over centers. We can discard the partial unit shells at the two ends at cost $O(T)=o(TL)$. [Uniform circle-discrepancy estimate and its smoothing proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/swap-stability-near-disks.md)

For a nonzero integer frequency vector $(b_j)$ in the last $k$ coordinates, put $g(z)=\sum_j b_j\sqrt{j+z}$ for $0\le z\le1$. This analytic function is not affine. Indeed an affine identity on an interval extends to positive real $z$, and the expansion at infinity first forces the affine polynomial to vanish and then gives $\sum_j b_j j^i=0$ for all $i\ge0$. The square-root binomial coefficients are nonzero at each order. The Vandermonde determinant gives the contradiction. In particular the zeros of $g''$ on $[0,1]$ are finite.

Pass to a subsequence with $s\to s_*$ modulo one. Restrict $a$ to the support of a smooth cutoff $w$ compactly inside one interval avoiding $a=0,1$, the wrap $a+s_*\in\mathbb Z$, and the zeros of $g''(\{a+s_*\})$. Write $g_s(a)=g(\{a+s\})$ on this support. Then $|g_s''|$ is bounded below and all needed derivatives are bounded uniformly for large indices. The omitted neighborhoods can have arbitrarily small total length, which bounds their sample probability by the zero-harmonic estimate. A finite smooth partition and uniform approximation of test functions of $a$ now reduce the product-law assertion to proving that each such $w$ times the given character has average tending to zero. This argument never replaces $s$ by $s_*$ in an oscillating phase.

Subdivide the consecutive integer shells into blocks of $h$ shells where $h\to\infty$, $h=o(\sqrt T)$ and $h=o(L)$, for instance $h=\lfloor\min(\sqrt L,T^{1/4})\rfloor$. An incomplete block contributes $O(hT)=o(LT)$. Write $m_0$ for the first integer in a complete block. Freeze $\sqrt{2R}$ at $\lambda=\sqrt{2m_0}$; the resulting error per site is $O((h+1)/\sqrt T)=o(1)$ for the fixed frequency vector. On the block the remaining radial weight in each shell is $f(a)=w(a)e(\lambda g_s(a))$.

For $m_0\le m<m_0+h$ apply Poisson summation to the smooth planar radial function $x\mapsto f(|x|-m)$, extended by zero outside the unit shell, on the translated lattice $\mathbb Z^2-u$. Translation contributes only a unit phase depending on the dual vector, constant throughout the block. Its zero Fourier coefficient is $2\pi\int_0^1(m+a)f(a)\,da=o(T)$ uniformly. In fact the second-derivative oscillatory integral estimate gives $O(T^{3/4})$. At a nonzero dual length $\rho=|v|$ the transform is

$$
2\pi\int_0^1 f(a)(m+a) J_0(2\pi\rho(m+a))\,da .                       \tag{4}
$$

The first two terms of the real large-argument expansion for $J_0$ give phases $e(\pm\rho(m+a))$ with amplitudes constant multiples of $\rho^{-1/2}(m+a)^{1/2}$ and $\rho^{-3/2}(m+a)^{-1/2}$, respectively. The remaining error in (4) is $O(T^{-3/2}\rho^{-5/2})$, summable over all nonzero dual vectors. [NIST DLMF, equation 10.17.3 and real-argument error bounds in §10.17(iii)](https://dlmf.nist.gov/10.17)

Fix $K=C\sqrt T$ for a sufficiently large constant depending on $g$ only. For $\rho>K$ the differentiated phase $\lambda g_s'(a)\pm\rho$ has absolute value at least $\rho/2$. All higher derivatives are $O(\rho)$. Repeated integrations by parts in $a$ bound the first oscillatory term in (4) by $O_A(T^{1/2}\rho^{-1/2-A})$ and the second by $O_A(T^{-1/2}\rho^{-3/2-A})$. The total high-frequency contribution is $o(T)$ per shell, for example with $A=4$.

For $1\le\rho\le K$, the total per-shell error from replacing $(m+a)^{1/2}$ by $m^{1/2}$ in the leading amplitude is $O(T^{-1/2}K^{3/2})$, and the absolute sum of the second amplitudes is $O(T^{-1/2}K^{1/2})$. The remaining leading terms have a factor independent of $m$,

$$
\left|\int_0^1 w(a)e(\lambda g_s(a)\pm\rho a)\,da\right|\ll T^{-1/4}.
$$

Indeed the second phase derivative has magnitude $\gg\sqrt T$. One can split off the interval where the first derivative has magnitude $\le T^{1/4}$; this interval has length $O(T^{-1/4})$. On its two sides the first derivative is monotone and has magnitude at least $T^{1/4}$, giving the same bound by integration by parts. The estimate holds uniformly for either sign and all $\rho$.

By geometric summation and summation by parts, the absolute block average of $\sqrt m\, e(\pm m\rho)$ is $O(\sqrt T\min(1,(h\|\rho\|)^{-1}))$, with the minimum interpreted as one at an integer. For $k'\ge1$ integer and $0<d\le1/2$, the number of $v$ with $|\,|v|-k'|\le d$ is $O(k'd+(k')^{2/3})$ by the ordinary circle estimate. Summing at the distances $1/h,2/h,4/h,\ldots$ from the nearest integer, with weights $1,1/2,1/4,\ldots$, gives

$$
\sum_{0<|v|\le K}|v|^{-1/2}\min\big(1,(h\||v|\|)^{-1}\big)
\ll K^{3/2}\frac{\log(2h)}h+K^{7/6}.
$$

This includes the exactly integral lengths. Multiplying by the leading factor $O(T^{1/4})$ bounds the nonzero-mode block average by $O(T\log(2h)/h+T^{5/6})=o(T)$. Since each full shell has $2\pi m+O(T^{2/3})$ sites, summing the block estimates proves the product law in (3).

## Passing to sizes and actual exchanges

The ordered list of all distances, including repetitions, gives exactly one term per cardinality $n$. Discrepancy on both sides of the $n$-th radius gives $R_n(u)=r_n+O(r_n^{-1/3})$ uniformly. For $H\le N$ the radius interval $[r_N,r_{N+H}]$ lies in a dyadic range and has length

$$
r_{N+H}-r_N=\frac{H}{\pi(r_N+r_{N+H})}\asymp H/\sqrt N\longrightarrow\infty .
$$

Changing from its site samples to the ranks $N<n\le N+H$ affects only $O(\sqrt N)$ sites in bounded-width endpoint shells, including partially counted tied shells. This is $o(H)$. For arbitrary $H>N$, discard radii below $\varepsilon r_{N+H}$, costing $O(\varepsilon^2 H)+o(H)$ ranks. Cover the rest between the two endpoints by a bounded number, depending on $\varepsilon$, of disjoint dyadic radial intervals. Subintervals of bounded length contribute $O_\varepsilon(\sqrt{N+H})=o(H)$ sites; on any remaining subsequence their lengths can be taken to tend to infinity. Apply the same radial result and then let $\varepsilon\downarrow0$. Thus (3) holds for $R=R_n(u)$ throughout each of the asserted cardinality-window limits.

A uniform tie estimate is helpful because the center may be chosen anew in each window. A circle of radius $R\ge1$ has at most two lattice sites unless some three sites determine its center. In the latter case subtracting their squared-distance equations and using Cramer's rule gives $u=v/q$ with $v\in\mathbb Z^2$ and an integer $1\le q\ll R^2$. Each tied site $p$ then gives $|qp-v|^2=(qR)^2$, a positive integer $O(R^6)$. The number of integer representations is at most four times its divisor count, and the divisor estimate gives $O_\epsilon(R^\epsilon)$ tied sites for every $\epsilon>0$, uniformly over the center. The first bound follows by distributing conjugate factors in $\mathbb Z[i]$. For the second, at any prescribed exponent $\alpha>0$, for large primes $p$ every exponent $e$ satisfies $e+1\le 2^e\le p^{\alpha e}$, and the finitely many remaining primes each require only a fixed multiplicative constant. Use $\alpha=\epsilon/6$. Changing the membership of tied sites therefore alters the virtual score at any specified site by $o(\sqrt R)$, since each pair of distinct sites belongs to at most three squares.

We spell out the use of (3). After passing to a subsequence of centers let $u=(s,t)\to(s_*,t_*)$ in bounded lattice representatives. At the east tangent put $\alpha=\{a+s\}$ and fix any finite set of columns $x=\lfloor R+s\rfloor-j$, $j\ge1$. With $d=j+\alpha$, the height of the two endpoints relative to the vertical center coordinate is $\tau_j=\sqrt{2Rd-d^2}$. For fixed $j$ it differs from $\sqrt{2R}\sqrt{j+\alpha}$ by $O_j(R^{-1/2})$, uniformly. Write $l_j=\sqrt{2d}$ and $z_\pm=\{t\pm\tau_j\}$. In the tangent calculation the normalized angular score at these endpoints is $\pm I(a,t,l_j)$ above the same baseline, where $I$ is the integral defining $G$ truncated at $l_j$ and the scale is $\sqrt R$. The difference $|I-G|\ll1/l_j$ is uniform, by integration by parts with the bounded primitive of the periodic zero-mean step integrand after setting $y=x^2/2$.

Given a positive gain tolerance $\delta$, start at a fixed $J$ large enough to put this truncation error below $\delta/20$. If $G(a,t)>0$, seek an upper exterior site and a lower interior site, in two different columns. The rounding penalties in their score difference are $2l_j(1-z_+)$ and $2l_j(1-z_-)$, respectively. If $G(a,t)<0$, seek a lower exterior and an upper interior site with penalties $2l_j z_-$ and $2l_j z_+$, respectively. Take the exterior column from the even indices and the interior column from the odd ones. It suffices to require the indicated rounding distances to belong to $(c\delta/(2\sqrt{j+1}),c\delta/\sqrt{j+1})$ for a small absolute $c$ and $0<\delta\le1$. This gives a positive distance from every tie at the selected endpoints for any fixed finite upper column cutoff $K'$. Hence polar-angle and radial approximations, variation in $t$ as it converges to $t_*$, the uniform tie-deletion error, and the single-swap codegree subtraction of at most three all preserve the lower gain $(2|G(a,t)|-\delta)\sqrt R$ when $R$ is large. Narrowing the test intervals by a fixed proportion absorbs every rounding approximation. Where this target is nonpositive, gain zero suffices.

In the limiting law (3), conditional on $a$, the phases for the different $j$ are independent uniform variables. For either sign choice and either required parity, the limiting probability that every suitable column fails is at most

$$
\prod_{J\le j\le K',\ j\ {\rm of\ the\ required\ parity}}
\left(1-c'\delta/\sqrt{j+1}\right).
$$

The two signs and both parity families can all be required to succeed by a union bound. Testing those four fixed collections of arcs, with the limiting center coordinate $t_*$, uses only events with boundary of zero product measure. This also avoids any sublevel boundary condition for $G$. Send $K'$ to infinity **after** the window limit. Each product tends to zero, so the east tangent gives the one-axis threshold in (1). Interchanging the axes and taking a union bound gives both at once, without assuming independence of the axes. Uniform continuity of $G$ and $R_n-r_n=o(1)$ give (1) as written. The subsequence argument proves uniformity because it works for any sequence of centers.

Finally write $G(f,t)=F(\{f+t\})-F(\{f-t\})$, with periodic continuous $F(s)=2^{-1/2}\int_0^\infty y^{-1/2}(\lfloor s-y\rfloor-(s-y)+1/2)\,dy$. Uniform convergence follows from the bounded periodic primitive at infinity. With the integral truncated at an integer $M$ its first derivative for $0<s<1$ is $2^{-1/2}(\sum_{k=0}^{M-1}(s+k)^{-1/2}-2\sqrt M)$. This converges uniformly on compact subintervals of $(0,1)$ by integral comparison, and so do the differentiated sums. Thus

$$
F''(s)=-\frac1{2\sqrt2}\sum_{k\ge0}(s+k)^{-3/2}\le-\frac1{2\sqrt2}.
$$

On each interval avoiding the at most two knots $f\pm t\in\mathbb Z$, one has $|\partial_f G(f,t)|\ge \|2t\|/(2\sqrt2)$, with $\|\cdot\|$ distance to the nearest integer. This follows by integrating $F''$ between the two fractional parts, which differ by at least $\|2t\|$. Continuity of the derivative on each piece fixes its sign if $\|2t\|>0$. The length of the set with $|G(f,t)|\le h$ is consequently $O(h/\|2t\|)$. For centers at distance at least $\kappa$ from $\mathcal H$, at least one coordinate satisfies $\|2u_j\|\gg\kappa$. The zero-harmonic sampling estimate above, or compactness and uniform continuity along any convergent center subsequence, bounds the frequency of the corresponding sublevel set of $\{r_n\}$. Applying (1) with $\delta=h$ gives (2).
