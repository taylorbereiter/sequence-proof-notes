# A parity-dependent asymptotic for closed walks of growing dimension

Let $T(r,k)$ count the $k$-step walks in $\mathbb Z^r$ that start and end at the origin. Each step either stays put or moves by one of the $2r$ signed coordinate vectors. Write $a_n=T(n,n)$. If $u$ is the unique positive root of

$$
u I_1(u)=I_0(u),
$$

where $I_\nu$ is the modified Bessel function of the first kind, then

$$
a_n=c_s(dn)^n\left(1+\frac{b_s}{n}+O(n^{-2})\right),
\qquad s=(-1)^n,\qquad d=\frac{2I_1(u)}{e}.
$$

The prefactors are

$$
c_+=\frac{2\cosh(u/2)}{\sqrt{u^2-1}},\qquad
c_-=\frac{2\sinh(u/2)}{\sqrt{u^2-1}}.
$$

The two signs correspond to even and odd $n$, respectively. The first relative corrections round to $b_+\approx-0.21996603302676890048$ and $b_-\approx-0.16486493118744464626$. Their exact expressions are given below. The following variant treats all walk lengths whose ratio to the dimension lies in a compact subinterval of $(0,\infty)$.

## The source and its earlier results

Seiichi Manyama introduced the sequence in 2019. Alois P. Heinz identified its walk interpretation, and Ilya Gutkovskiy gave the exact generating function. Václav Kotešovec recorded the leading diagonal equivalent and decimal values of both parity factors on October 27, 2019. The record presents the equivalent as a formula. A November 29, 2026 contribution by Le Duy Phuc identifies $d$ in terms of the positive Bessel root above. We give a proof, evaluate the two parity factors in closed form, and obtain a first correction and a limit law. [A328716 source record](https://github.com/oeis/oeisdata/blob/6b5fcbcdef742e465f12f6805141455f6ca298eb/seq/A328/A328716.seq#L8-L10)

Kotešovec also posed a fixed-dimension question for the parent array A328718. For each fixed $r\ge1$, as $k$ tends to infinity the equivalent is $(2r+1)^{k+r/2}/(2^r(\pi k)^{r/2})$. The statement and a Lean proof by GitHub contributor nijv have both merged at Left to Solve. The regime in this note has $r\to\infty$ with $k/r$ bounded above and away from zero. A search on November 30, 2026 found the two fixed-row pull requests and no pull request indexed by A328716. The registry contains the fixed-row statement. We make no claim about priority over unindexed work. [A328718 source record](https://github.com/oeis/oeisdata/blob/6b5fcbcdef742e465f12f6805141455f6ca298eb/seq/A328/A328718.seq#L5-L7) · [statement #69405](https://github.com/lefttosolve2/open-math-agents/pull/69405) · [proof #82523](https://github.com/lefttosolve2/open-math-agents/pull/82523)

## The uniform expansion

Fix a compact interval $K\subset(0,\infty)$. Let $r,k$ be positive integers with $\alpha=k/r\in K$. In this section $u=u(\alpha)>0$ solves $uI_1(u)/I_0(u)=\alpha$. Define

$$
\begin{aligned}
\tau&=u/2, & V&=u^2-\alpha^2, &s&=(-1)^k,\\
A_s&=e^\tau+s e^{-\tau}, &
m_1&=\tau\frac{e^\tau-s e^{-\tau}}{A_s},&
m_2&=\tau^2+m_1,\\
K_3&=2u^2-2\alpha V, &
K_4&=4u^2-2V^2-2\alpha K_3 .
\end{aligned}
$$

Then, uniformly in $\alpha\in K$ as $r\to\infty$,

$$
T(r,k)=
\left(\frac{k}{e}\right)^k I_0(u)^r
\left(\frac{2}{u}\right)^k
\sqrt{\frac{\alpha}{V}}\,A_s
\left(1+\frac{b_s(\alpha)}{r}+O_K(r^{-2})\right),
$$

where

$$
b_s(\alpha)=
\frac{1}{12\alpha}+\frac{K_4}{8V^2}
-\frac{5K_3^2}{24V^3}+\frac{K_3m_1}{2V^2}-\frac{m_2}{2V}.
\tag{1}
$$

On the diagonal $\alpha=1$, $K_3=2$ and $K_4=4V-2V^2$. Consequently $b_s=b_s(1)$ in the introductory formula.

### Derivation

Put $F(z)=I_0(2z)=\sum_{j\ge0}z^{2j}/(j!)^2$. A closed walk uses each signed direction $+e_i$ as often as $-e_i$. If this common count is $j_i$ and there are $h$ stationary steps, then the walk has $k=h+2\sum_i j_i$ steps and $k!/(h!\prod_i(j_i!)^2)$ orderings. Summing gives

$$
T(r,k)=k![z^k]e^zF(z)^r.
\tag{2}
$$

For $\tau>0$ introduce the even-valued random variable
$\mathbb P_\tau(Y=2j)=\tau^{2j}/((j!)^2F(\tau))$. With $D=\tau\,d/d\tau=u\,d/du$, its mean is $D\log F(\tau)=uI_1(u)/I_0(u)$ and its variance is $D^2\log F(\tau)>0$. These facts follow by differentiating the series, as does $I_0'(u)=I_1(u)$. Its mean tends to zero with $\tau$, and tends to infinity as $\tau\to\infty$. For the latter limit, the sum of any fixed initial segment of the series is dominated by the next term as $\tau\to\infty$, so $\mathbb P_\tau(Y\le M)\to0$ for each fixed $M$. Thus the mean increases strictly from zero to infinity. The chosen $u(\alpha)$ exists uniquely, and for $\alpha\in K$ the parameters $\tau$ range over a compact subset of $(0,\infty)$.

Termwise differentiation gives $D^2 I_0(u)=u^2 I_0(u)$. Hence $D\alpha=V=u^2-\alpha^2$. The successive cumulants $D V$ and $D^2 V$ are $K_3,K_4$ above. In particular $V$ is bounded away from zero on $K$.

Cauchy's formula on the circle of radius $\tau$, paired at $\theta$ and $\theta+\pi$, gives exactly

$$
\frac{[z^k]e^zF(z)^r}{F(\tau)^r\tau^{-k}}=
\frac1{2\pi}\int_{-\pi/2}^{\pi/2}
\left(e^{\tau e^{i\theta}}+s e^{-\tau e^{i\theta}}\right)
\left(\frac{F(\tau e^{i\theta})}{F(\tau)}\right)^r e^{-ik\theta}\,d\theta .
\tag{3}
$$

The second factor before exponentiation is a characteristic function. The positive masses at $Y=0,2$ force its modulus to be strictly less than one for $0<|\theta|\le\pi/2$. This gives uniform exponential decay outside any fixed neighborhood of zero. In a sufficiently small common neighborhood the logarithm has expansion

$$
\log\frac{F(\tau e^{i\theta})}{F(\tau)}-i\alpha\theta
=-\tfrac12 V\theta^2-\tfrac{i}{6}K_3\theta^3
+\tfrac1{24}K_4\theta^4+O_K(\theta^5).
$$

The amplitude in (3), divided by $A_s$, is $1+i m_1\theta-m_2\theta^2/2+O_K(\theta^3)$. Set $y=\sqrt r\,\theta$. Besides the leading Gaussian, the terms of relative order $1/r$ have Gaussian average

$$
\mathbb E\left[
\frac{K_4 Z^4}{24}-\frac{K_3^2 Z^6}{72}
+\frac{K_3m_1 Z^4}{6}-\frac{m_2 Z^2}{2}\right]
=\frac{K_4}{8V^2}-\frac{5K_3^2}{24V^3}
+\frac{K_3m_1}{2V^2}-\frac{m_2}{2V},
$$

where $Z$ is centered normal with variance $1/V$. The leading integral is $A_s/\sqrt{2\pi r V}$.

For the remainder, the real part of the logarithmic phase is at most $-c_K\theta^2$ near zero. Restricting to $|y|\le r^{1/20}$ thus costs $O_K(e^{-c'_K r^{1/10}})$ at the scale of the Gaussian integral. There the Taylor expansions of the phase through degree five and the amplitude through degree three give, after exponentiation and multiplication, a remainder bounded by $C_K r^{-2}(1+|y|^{16})e^{-c''_K y^2}$ in the integrand. Indeed the exponent beyond the quadratic is $O_K(|y|^3/\sqrt r)$, uniformly small on this range, and the phase Taylor remainder is $O_K(|y|^6/r^2)$. Terms of orders $r^{-1/2}$ and $r^{-3/2}$ are odd in $y$ and integrate to zero. Compactness and positivity give a common lower bound for both $A_s$. Multiplying the resulting coefficient equivalent by $k!$, Stirling's first correction $1/(12k)$ supplies the first term in (1). This proves the expansion. Large-power saddle methods are treated systematically in Flajolet and Sedgewick, *Analytic Combinatorics*, Theorem VIII.8. [Book](https://algo.inria.fr/flajolet/Publications/book.pdf)

## How many steps stay put?

Choose a walk uniformly among the $T(r,k)$ possibilities and write $J$ for its number of stationary steps. Uniformly for $\alpha\in K$, the total variation distance from $J$ to a Poisson random variable of mean $\tau=\tau(\alpha)$, conditioned to have parity $k\bmod2$, is $O_K(r^{-1})$.

To see this, mark each stationary step by $t$. The probability generating function is the ratio of the coefficients in (2) with $e^z$ replaced by $e^{tz}$ in the numerator. In (3) this changes only the amplitude. For all complex $|t|\le2$, that amplitude and its first several derivatives in $\theta$ are uniformly bounded. The same argument, keeping the leading term and an additive $O_K(r^{-1})$ at the scale of the Gaussian integral, yields

$$
\mathbb E[t^J]=\frac{e^{t\tau}+s e^{-t\tau}}{A_s}+O_K(r^{-1})
\qquad (|t|\le2).
$$

The displayed quotient is the generating function for the stated conditioned Poisson law. Cauchy's coefficient inequality on $|t|=2$ bounds the error of its $j$-th probability by $C_K\,2^{-j}/r$. Summation gives the asserted total variation bound. The two diagonal parity classes have different limiting distributions even though their exponential growth rates agree.

The expansion also gives the first correction to every probability. Let $P$ have the conditioned Poisson law, put $q_j=\mathbb P(P=j)$, and define

$$
H(j)=\frac{K_3}{2V^2}j-\frac{1}{2V}j^2,\qquad
\overline H=\mathbb E H(P)=\frac{K_3m_1}{2V^2}-\frac{m_2}{2V}.
$$

Then

$$
\mathbb P(J=j)=q_j\left(1+\frac{H(j)-\overline H}{r}\right)
+O_K(2^{-j}r^{-2}).
\tag{4}
$$

Indeed the normalized marked amplitude in (3) has the exact expression $\sum_j q_j t^j e^{ij\theta}$, using the same normalization $A_s$ for all $t$. The linear and quadratic terms of $e^{ij\theta}$ give $ij$ and $-j^2/2$, respectively. Thus the part of the Gaussian correction depending on $j$ is $H(j)$. The common phase correction cancels when dividing by the unmarked coefficient, leaving $H(j)-\overline H$. All amplitude derivatives used in the error estimate are bounded uniformly on $|t|\le2$, so Cauchy's inequality gives the remainder in (4). Consequently

$$
d_{\rm TV}\big(\mathcal L(J),\mathcal L(P)\big)
=\frac{\mathbb E|H(P)-\overline H|}{2r}+O_K(r^{-2}).
$$

The displayed numerator is strictly positive for each $\alpha$ and either parity. The quadratic $H(j)$ is nonconstant on each unbounded parity class, and $P$ assigns positive probability to each member of its class. Continuity in $\alpha$, by uniform exponential decay of $q_j$ on $K$, gives a positive minimum over $K$ and both parities. Thus the order $1/r$ is sharp.

## Reproducible arithmetic

The companion program uses integer arithmetic to reproduce the first 20 terms supplied in the OEIS record, and checks 32 small walk histograms against independent coordinate-by-coordinate enumeration. It certifies the first 50 decimal places of $u,d,c_+,c_-,b_+,b_-$ by rational enclosures of Bessel and exponential series and by rational bounds for square roots. Sample outputs, truncated here, are

| Quantity | Certified prefix |
|---|---|
| $u$ | $1.60827947172687926694483730999768$ |
| $d$ | $0.80471040591952022066254583319306$ |
| $c_+$ | $2.12946224998808159475495497306365$ |
| $c_-$ | $1.41895599765442326065627853417221$ |

For the integer calculation put $B(x)=\sum_{m\ge0}x^m/(m!)^2$ and $g_m=(m!)^2[x^m]B(x)^r$. Comparing coefficients in $B(B^r)'=rB'B^r$ gives $g_0=1$ and

$$
m g_m=\sum_{j=1}^m ((r+1)j-m)\binom mj^2\,g_{m-j}.
$$

The exact number of walks with $k-2m$ waits is $\binom{k}{2m}\binom{2m}m g_m$. The program uses those counts to compare the leading and two-term approximations both on and off the diagonal. [Standard-library Python checker](check_lattice_walk_diagonal.py)
