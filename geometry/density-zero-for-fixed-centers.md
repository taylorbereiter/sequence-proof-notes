# Fixed centers attain a near-optimal square count on a density-zero set

Let $D(n)$ denote the greatest square count in a full $n$-site lattice disk. Fix any finite list $U$ of centers modulo $\mathbb Z^2$. For every sequence $\eta_n\to0$ of nonnegative numbers, the sizes $n$ at which one of these centers comes within $\eta_n n^{3/4}$ squares of $D(n)$ have natural density zero. All choices at a boundary tie are allowed. In particular, almost every size requires a center outside the list, even to attain the best circular count. This applies to all rational centers up to any fixed denominator.

The key probabilistic statement is stronger. In the phase distribution of the third term, each *prescribed* center $u$ almost surely fails to be even a local maximum. The quantifier fixes $u$ before sampling the phases. Every continuous sample field still attains a maximum on the torus.

## The circular average near a single center

Use the continuous random field $\mathcal P(\theta,u)$ from the [uniform asymptotic](uniform-third-term.md) and the [limiting distribution](third-term-distribution.md). Its coordinates $\theta_d$ are independent and uniform modulo one, indexed by positive squarefree $d$. A dual vector $v\ne0$ has $|v|=m\sqrt d$ for a unique $d,m$. Fix $u$, write $e_t=(\cos t,\sin t)$, and consider

$$
X_h=\frac1{2\pi}\int_0^{2\pi}\mathcal P(\theta,u+h e_t)\,dt-\mathcal P(\theta,u).
$$

The local average of the spatial character of $v$ multiplies it by $J_0(2\pi h|v|)$. This follows directly from the angular integral for the Bessel function. In particular $|1-J_0(s)|\le C\min(s^2,1)$ and $J_0(s)<1$ for all $s>0$, by averaging the cosine. Splitting up the absolutely convergent series gives $X_h=\sum_d X_{h,d}$ in independent, centered variables. The $m$th harmonic in the phase $\theta_d$ is a cosine with amplitude

$$
\frac{A_{dm^2}(u)}{\pi^2(m\sqrt d)^{5/2}}
\big(J_0(2\pi hm\sqrt d)-1\big),\qquad
A_k(u)=\sum_{|v|^2=k}\cos(2\pi v\cdot u).
$$

Different positive $m$ are orthogonal in that phase. The variance $\sigma_h^2=\mathbb E X_h^2$ is therefore half the sum of all squared amplitudes. We will use the two estimates

$$
\sigma_h^2\gg \frac{h^3}{\log(1/h)},\qquad
\sum_{d\le h^{-3/2}}\mathbb E X_{h,d}^2\ll_\epsilon h^{13/4-4\epsilon}
$$

for all sufficiently small $h$, uniformly in $u$. For the lower bound take primes $p\equiv1\bmod4$ in $[h^{-2},2h^{-2}]$. Their number is $\gg h^{-2}/\log(1/h)$. For each such prime, some $m\in\{1,2,3,4,8\}$ has $|A_{pm^2}(u)|\ge b$ for an absolute $b>0$. Here is the finite observation behind this fact. The eight representations of $p$ by two squares, multiplied by $m$, give all representations of $pm^2$ for these five $m$. Divisibility of a sum of two squares by $3$ or $4$ forces both coordinates divisible by $3$ or $2$, respectively. Apply this repeatedly. The eight unit complex numbers $\exp(2\pi i v\cdot u)$ at $|v|^2=p$ have real power sums by conjugate pairing. Their power sums of orders $1,2,3,4,8$ cannot all vanish. Indeed, if the first four do, Newton's identities make the elementary symmetric polynomials $e_1,\ldots,e_4$ zero. Since all roots are unit, $e_{8-j}=e_8\overline{e_j}$, hence $e_5,e_6,e_7$ vanish too. Newton's identity then makes the eighth power sum $-8e_8$, of magnitude eight. Compactness of the space of eight unit roots gives the uniform lower bound. The arguments $2\pi hm\sqrt p$ lie in a compact subset of $(0,\infty)$, where $1-J_0$ is bounded below. The one successful harmonic of every prime contributes $\gg h^5$ to the variance, yielding the first estimate. [Primes in arithmetic progressions, Bennett, Martin, O'Bryant and Rechnitzer](https://arxiv.org/abs/1802.00085)

For the upper estimate use $|A_k(u)|\le r_2(k)\ll_\epsilon k^\epsilon$. For $d\le h^{-3/2}$ put $x=h\sqrt d\le1$. Orthogonality in $\theta_d$ gives

$$
\mathbb E X_{h,d}^2\ll_\epsilon d^{-5/2+2\epsilon}
\sum_{m\ge1}m^{-5+4\epsilon}\min((mx)^4,1)
\ll_\epsilon d^{-5/2+2\epsilon}x^{4-4\epsilon}
=h^{4-4\epsilon}d^{-1/2}.
$$

Split at $m=1/x$ to obtain the second inequality. Summing over $d$ proves the asserted estimate. Fix $0<\epsilon<1/32$ henceforth.

## Small independent terms and a tail event

After division by $\sigma_h$, the part $d\le h^{-3/2}$ tends to zero in mean square. For every remaining $d$, summing the bounds on the amplitudes without using the small-argument Bessel estimate gives

$$
\|X_{h,d}\|_\infty\ll_\epsilon d^{-5/4+\epsilon}
\ll_\epsilon h^{15/8-3\epsilon/2}=o(\sigma_h).
$$

Thus the normalized high-index sum tends in law to a standard real Gaussian as $h\downarrow0$. To see this directly, its independent centered summands have variances summing to $1+o(1)$ and their largest absolute value tends to zero. In their characteristic functions, the total cubic Taylor error at any fixed frequency is bounded by a constant times that largest value times their total variance. Multiplying the characteristic functions gives the Gaussian limit. The countably infinite product can first be truncated with an arbitrarily small variance tail at each $h$, justified by the convergent defining series. The negligible low-index part gives the same limit for $X_h/\sigma_h$.

Take $h_j=2^{-j}$. For each fixed $d$, the variance bound above shows $\sum_j \mathbb E X_{h_j,d}^2/\sigma_{h_j}^2<\infty$. By Chebyshev's inequality and Borel–Cantelli, removing any finite number of phase coordinates changes the normalized sum by a quantity tending to zero almost surely. The event $\limsup_j X_{h_j}/\sigma_{h_j}>1$ therefore agrees up to a null set with an event independent of any prescribed initial segment of coordinates. Kolmogorov's zero-one law applies. Its probability is positive: the Gaussian limit gives a positive limiting probability for the events $X_{h_j}/\sigma_{h_j}>2$, and their upper limit has at least this probability. It follows that the circular mean strictly exceeds the value at the center for arbitrarily small radii, almost surely. The same argument applied to $-X_h$ rules out a local minimum there as well.

## Consequences for actual sizes

For finite $U$, the nonnegative continuous phase function

$$
G_U(\theta)=\max_z\mathcal P(\theta,z)-\max_{u\in U}\mathcal P(\theta,u)
$$

has probability zero of equaling zero, by the preceding result and a finite union. Therefore the measure of the closed set $\{G_U\le t\}$ tends to zero as $t\downarrow0$. By phase equidistribution, for each fixed $t>0$ that measure bounds the upper density of sizes whose phases belong to the closed set. The uniform third-term formula, including boundary ties, turns a deficit at most $\eta_n n^{3/4}$ into $G_U(\theta(n))=o(1)$. Let $t$ decrease to zero to obtain the density-zero assertion. Replacing $D(n)$ by the unrestricted $S(n)$ gives the same conclusion.

More strongly, for fixed $m$ a researcher can choose the best list of at most $m$ centers *after* specifying the range $n\le N$. Even then the fraction of sizes captured with a vanishing normalized tolerance tends to zero. One may also allow centers within $\delta_N$ of the list, with any $\delta_N\to0$. Otherwise choose a counterexample subsequence of lists and pass to one where all $m$ entries converge, repeating entries as needed. Uniform continuity in the center shows that the resulting fixed limiting list captures the same positive fraction within a new vanishing normalized tolerance. The same closed-set argument, after discarding any fixed initial segment of sizes, contradicts this. This uniform statement fixes the number of centers available in an entire range. It allows the successful choice among them to vary with each $n$.
