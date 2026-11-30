# Simultaneous primality of arbitrarily many decimal digit-power sums

For an integer $n$, let $h_d(n)$ count its occurrences of the decimal digit $d$, and put $S_i(n)=\sum_{d=1}^9 d^i h_d(n)$. Fix any positive integer $r$. There are infinitely many primes $p$ such that $S_1(p),\ldots,S_r(p)$ are all prime. In fact, for every $A>0$, all but $O_{r,A}(T/(\log T)^A)$ integer widths $N\in[T,2T]$ satisfy, uniformly for $10^N\le x\le 10^{N+1}$,

$$
\#\{p\le x:p,\ S_1(p),\ldots,S_r(p)\text{ are prime}\}
\ \gg_r\ \frac{\pi(x)}{(\log\log x)^r}.
$$

The constant can depend on $r$. The order of the quantifiers permits a different prime for each $r$. The proof counts only primes containing every nonzero digit, so their tested values $S_1(p),\ldots,S_r(p)$ are strictly increasing. For the first three and four powers, the corresponding sequences were introduced by Michel Lagneau. [Three powers](https://oeis.org/A176179) · [Four powers](https://oeis.org/A176196)

The final section determines the leading term. In a set of decimal decades of natural density one, the count is asymptotic to $K_r\pi(x)/(\log\log x)^r$, with $K_r>0$ given by an Euler product. For $r\ge2$ the reciprocal sum of the qualifying primes above $y$ is asymptotic to $K_r(\log\log y)^{1-r}/(r-1)$ at every threshold as $y\to\infty$. These joint statements build on the literature on prime values of one digital function. [Harman](https://cs.uwaterloo.ca/journals/JIS/VOL15/Harman/harman2.html) · [vibefrtz](https://doi.org/10.5281/zenodo.22093371)

For a concrete example with ten powers, take $p=666622228229$. Its first three sums are $53,313,2153$, and the tenth is $4802397073$. Trial division certifies all eleven primes in this example. The ten-power constant lies between 139,103 and 139,104. [Example and exact checker](check_prime_power_chain.py) · [Ten-power constant](ten-power-constant.md)

## A box of histograms with positive prime mass

Write $L_i(t)=\sum_{d=1}^9 d^i t_d$, $c_i=\sum_{d=1}^9 d^i$. The linear parts of any two $L_i$ are independent over $\mathbb Q$, as their first two coefficients are $1,2^i$. In particular this is a system of finite Cauchy–Schwarz complexity: for any one form, take the singleton classes of its competitors.

For a parameter $w\ge3$ let $W=\prod_{\ell\le w,\ \ell\ \mathrm{prime}}\ell$. For integer $T$ large in terms of $w,r$, put

$$
B=\lfloor\sqrt T/W\rfloor,\qquad m=\lfloor N/(10W)\rfloor,\qquad
h_d=W(m+t_d)+{\bf1}_{d=1},\quad t\in\{1,\ldots,B\}^9.
$$

These are distinct integral histograms. Each $h_d=N/10+O(\sqrt T)$, and their sum is smaller than $N$ for large $T$. All digit-power sums equal $1\bmod W$, so in particular $3\nmid S_1(h)$. This explicitly addresses the restriction $p\equiv S_1(p)\pmod9$. The outputs of the forms are

$$
S_i(h)=W(c_i m+L_i(t))+1.
$$

By Martin, Mauduit and Rivat, Theorem 2.3, the number of primes $\le x$ with any one of these histograms is $\gg \pi(x)T^{-9/2}$. Indeed the nine normalized deviations from $(\log_{10}x)/10$ remain in a fixed compact set, so the Gaussian factor is bounded below. The residue is coprime to 9 and the prime number theorem in that fixed progression gives the needed positive main term. The uniform error is $O_\varepsilon(\pi(x)T^{-5+\varepsilon})$. [Martin, Mauduit and Rivat, Theorem 2.3 and equations (7)–(8)](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=6)

## Almost all box centers

Let $M=c_r B$, so that $L_i(t)\in[1,M]$. Set $\Lambda'(n)=(\log n){\bf1}_{n\ {\rm prime}}$, and on $[1,M]$ use the functions

$$
F_i(a)=\frac{\varphi(W)}{W}\Lambda'(W(c_i m+a)+1).
$$

For each fixed integer $s\ge2$, for all but $O_{r,w,A}(T/(\log T)^A)$ of the widths, simultaneously for $1\le i\le r$,

$$
\|F_i-1\|_{U^s[1,M]}\le \epsilon_{r,s}(w)+o_{r,w,s}(1),
\qquad\epsilon_{r,s}(w)\longrightarrow0.
\tag{1}
$$

For the von Mangoldt function $\Lambda$, apply Theorem 1.3(i) of Matomäki, Radziwiłł, Shao, Tao and Teräväinen (MRSTT) to the $W$-tricked residue 1, interval length $M$ and starts $c_i m$. For fixed $w,r$, the starts occupy $O_r(1)$ dyadic ranges $X\asymp_{w,r}T$, and $M$ is between $X^{1/3+\varepsilon}$ and $X^{1-\varepsilon}$, for example with $\varepsilon=1/12$, for large $T$. The normalized interval norm is constant on each unit interval of starts because $M$ is an integer. The real exceptional-measure bound therefore counts exceptional integer starts as well, allowing one unit at each dyadic endpoint. A given start $c_i m$ receives at most $10W$ widths $N$; a union bound over the fixed set of $i$ proves the assertion. [MRSTT, *Higher uniformity II*, Theorem 1.3(i), including the definition of the interval norm](https://arxiv.org/pdf/2411.05770#page=8)

For the replacement by $\Lambda'$, all relevant arguments range in an interval of length $WM=O_r(\sqrt T)$ at height $\asymp_r T$. For any exponent $j\ge2$ this contains $O_r(1)$ $j$-th powers: consecutive squares near $T$ are spaced $\gg\sqrt T$, and for larger $j$ the mean value theorem gives the same lower bound for consecutive $j$-th powers at that height. Equivalently, the derivative of $x^{1/j}$ on this interval is $O_r(T^{-1/2})$, uniformly in $j\ge2$. Only $O_r(\log T)$ exponents occur. Thus at most $O_r(\log T)$ arguments differ, each by $O_r(\log T)$. In a normalized $U^s$ cube sum, fixing the base vertex in a set of size $E$ leaves $O_s(EM^s)$ cubes, out of $\asymp_s M^{s+1}$. The resulting norm of the difference is $O_{r,s}(\log T)((\log T)/M)^{1/2^s}=o_{r,w,s}(1)$. This proves (1) for prime-only weights.

## One majorant for the different translations

We record why (1) can be used for a product of these unbounded functions. For each fixed complexity bound $D$ there is a nonnegative function $\nu$, pseudorandom at location zero and scale $M$ to accuracy $o_{w\to\infty;D,r}(1)+o_{T\to\infty;D,r,w}(1)$, such that

$$
1+F_i(a)\le C_{r,D}\,\nu(a)\qquad(1\le a\le M,\ 1\le i\le r).
\tag{2}
$$

Here pseudorandomness is the linear-forms condition of MRSTT Definition 7.1. The translated common-majorant argument appears in the proof of Theorem 1.7, immediately after (10.9), of Matomäki, Shao, Tao and Teräväinen, *Higher uniformity I*. That proof uses the shifted sieve weights of Lemma 9.6 at a common origin. The majorization part only requires that the short interval have length at least a positive power of its location. We give the localization details for our shifts. [Part I, Lemma 9.6](https://arxiv.org/pdf/2204.03754#page=86) · [Part I, proof of Theorem 1.7](https://arxiv.org/pdf/2204.03754#page=97) · [Part II, Definition 7.1](https://arxiv.org/pdf/2411.05770#page=79)

Take the squared truncated-divisor sieve weights from Part I, Lemma 9.6(1), with arguments $W(a+c_i m)+1$. Their cutoff can be taken $R=M^\gamma$, with $\gamma>0$ small in terms of $D$, independent of $w$. With the smooth cutoff normalized as in that lemma, write the weights as $\nu_i$. They majorize $F_i/C_D$ on our interval: at a prime the truncated divisor sum has only the divisor 1, and $\log R\asymp_D\log T$. Include the constant weight 1 and let $\nu=(1+\sum_i\nu_i)/(r+1)$. The fixed factor $r+1$ is absorbed in $C_{r,D}$.

For precision, the linear-forms test for this average expands into mixed tests with potentially different shifts $c_{i_j}m$ at the different forms $\psi_j$. There are a bounded number of forms, with bounded integral slopes and pairwise independent linear parts. Expand the squared weights into their truncated divisor sums. For each divisor tuple the congruence indicator is periodic modulo the least common multiple of its divisors. The volume-packing estimate in Green and Tao, proof of Theorem D.3, replaces its sum by its modular density times volume. The error is $O_D(qM^{d-1})$ for period $q$ in dimension $d$; the numbers of tuples, their periods and coefficient bounds together cost $R^{O_D(1)}(\log R)^{O_D(1)}$. Our choice of $\gamma$ makes this $o(M^d)$ after multiplication by $M^{d-1}$. The error bound is independent of all constant terms. This step matters because the shifts can exceed $M$.

The remaining divisor-density calculation is exactly equation (D.4) and the mixed computation (D.24) of Green and Tao. For $p\le w$ each argument $W(\psi_j+c_{i_j}m)+1$ equals 1 modulo $p$, and the factors are canceled by $\varphi(W)/W$ in each weight. For $p>w$, take $w$ larger than the nonzero minors needed to distinguish each pair of slopes in the bounded family of tests. Hyperplane intersections then have codimension two, independently of the translations, and the normalized Euler factor is $1+O_D(p^{-2})$. The exceptional primes in (D.4) are therefore all $\le w$. With $w$ fixed first, its error tends to zero with $T$, independently of the shifts. The product over $p>w$ is $1+O_D(\sum_{p>w}p^{-2})$. These estimates give (2), including for mixed products and constant factors. [Green and Tao, *Linear equations in primes*, Appendix D, especially (D.4) and (D.24)](https://arxiv.org/pdf/math/0606088#page=68)

## Counting the prime-valued forms

Apply MRSTT's generalized von Neumann theorem (Lemma 8.4) to the box $t\in[1,B]^9$, using the common majorant (2) at scale $M=c_rB$. All forms map the box into $[1,M]$. The degree of uniformity and $D$ can be fixed in terms of $r$ alone by finite complexity. Expand $\prod_iF_i=\prod_i(1+(F_i-1))$. Each nonconstant term has a factor satisfying (1); constant factors, and any differences $F_i-1$, are dominated after dividing by $C_{r,D}$. Lemma 8.4 bounds every error by $(o_{w\to\infty;r}(1)+o_{T\to\infty;r,w}(1))M^9$. The two-limit use follows also by the sequential version of that lemma: failure of any fixed error tolerance for arbitrarily small majorant and uniformity parameters at arbitrarily large scales would give a sequence contradicting its conclusion. [MRSTT, Lemma 8.4](https://arxiv.org/pdf/2411.05770#page=93)

First choose $w=w(r)$ large enough that the sum of the limiting errors, including the fixed scale ratio $M^9/B^9=c_r^9$, is below $B^9/4$. Then take $T$ sufficiently large. We obtain

$$
\sum_{1\le t_1,\ldots,t_9\le B}\prod_{i=1}^r F_i(L_i(t))\ \ge\ \tfrac12 B^9
$$

for all but $O_{r,A}(T/(\log T)^A)$ widths. Each nonzero summand is $O_r((\log T)^r)$, and has all $r$ values prime. Thus $\gg_r B^9/(\log T)^r$ distinct histograms qualify. Since $W=W(r)$ is now fixed, $B^9\gg_r T^{9/2}$; multiplying the number of qualifying histograms by their individual prime mass proves the claimed bound.

## Leading count and reciprocal tail for every fixed $r$

Let $P_r(x)$ denote the count in the first display. For a prime $\ell$, define the local factor by averaging over the nine independent residues of $h$:

$$
\beta_\ell=(1-1/\ell)^{-r}\,
\mathbb P_{h\in\mathbb F_\ell^9}
       \big(L_i(h)\ne0\ \text{for every }1\le i\le r\big),
\qquad
K_r=\frac32\prod_\ell\beta_\ell.
\tag{3}
$$

Put $L=\log_{10}x$, $\mu_i=c_i/10$, and $D_r(L)=\prod_{i=1}^r\log(\mu_i L)$. For every fixed tolerance $\eta>0$ and every $A>0$, all but $O_{r,\eta,A}(T/(\log T)^A)$ of the widths $N\in[T,2T]$ satisfy

$$
\left|\frac{P_r(x)D_r(L)}{\pi(x)}-K_r\right|\le\eta
\quad\text{for all }10^N\le x\le10^{N+1}
\tag{4}
$$

once $T$ is sufficiently large in terms of $r,\eta,A$. Thus $P_r(x)\sim K_r\pi(x)/D_r(L)$ uniformly across a set of decimal decades of natural density one. For example, to obtain one such set, use tolerance $1/j$ on successive groups of dyadic blocks whose exceptional proportions are at most $1/j$, increasing $j$ only when the requisite thresholds have been reached. For $r\ge2$ there is also an equivalent at every real threshold $y\to\infty$:

$$
\sum_{\substack{p>y\\p,\ S_1(p),\ldots,S_r(p)\ \mathrm{prime}}}\frac1p
\sim \frac{K_r}{r-1}(\log\log y)^{1-r}.
\tag{5}
$$

Every factor in (3) is positive: $h=(1,0,\ldots,0)$ avoids every hyperplane over every prime field. For all but finitely many $\ell$ the rows $L_i,L_j$ have independent reductions for all $i\ne j$, since their first two columns give minors $2^j-2^i$. Each single zero event has probability $1/\ell$. Each pair of zero events then has probability $1/\ell^2$, so the first two inclusion–exclusion bounds give $\beta_\ell=1+O_r(\ell^{-2})$. Thus (3) converges to a strictly positive finite constant. The $3/2$ accounts for the distribution of the digit histograms of primes. For $r\le9$ the finite product formula in the companion note follows by the Vandermonde calculation. [Independent-row factors and counts](simultaneous-prime-digit-sums.md)

### Transfer on a fixed central window

Fix $C\ge1$ and $0<\delta<1$, and let $w\ge3$. For this argument set $B=\lfloor\delta\sqrt T/W\rfloor$, $H=WB$ and $m=\lfloor N/(10W)\rfloor$. Take a grid of histogram cells of side $H$, anchored at $Wm{\bf1}$. Use all offsets $j=(j_1,\ldots,j_9)$ with $-J\le j_d<J$, for $J=\lceil 3(C+1)/\delta\rceil$. For fixed parameters and large $T$ their union contains the full cube $\|h-L{\bf1}/10\|_\infty\le C\sqrt L$, simultaneously for the specified $x,N$. It lies in the larger cube of radius $O((C+1)\sqrt T)$. Each cell has integer lower corner $a_d=Wm+j_d H$, with the lower face excluded and upper face included.

Split a cell into residues $b\in\{-W+1,\ldots,0\}^9$, writing $h=a+Wt+b$ with $1\le t_d\le B$. If some $L_i(b)$ is a nonunit modulo $W$, its output is composite throughout this central cell for large $T$. For an admissible $b$, write

$$
L_i(a+b)=Wn_i+\rho_i,\qquad 1\le\rho_i\le W,\quad (\rho_i,W)=1.
$$

The weight $F_i(z)$ for this cell and residue is now $(\varphi(W)/W)\Lambda'(W(n_i+z)+\rho_i)$, with $1\le z\le M=c_rB$. The integers $n_i=c_im+B L_i(j)+(L_i(b)-\rho_i)/W$ have the same bounded-multiplicity property as above for each fixed $i,j,b$. Theorem 1.3(i) is uniform in the reduced residue, and the mixed-majorant calculation (2) works verbatim for $\rho_i$ coprime to $W$. Its local factors below $w$ only use this coprimality. After a union bound over the finitely many boxes and residues, (1) and (2) therefore apply to every admissible class together, outside $O_{r,C,\delta,w,A}(T/(\log T)^A)$ widths.

The generalized von Neumann argument now estimates the whole product in each admissible class as

$$
\sum_{t\in\{1,\ldots,B\}^9}\prod_i F_i(L_i(t))
=B^9\big(1+e_w+o_{T\to\infty;r,C,\delta,w}(1)\big),
\qquad |e_w|\le\epsilon_{r,C,\delta}(w)\longrightarrow0.
$$

The bounds are uniform in the admissible residues and cells; the errors $e_w$ may differ between them. The cumulatively summed error stays relative to the admissible main term, because it is bounded separately relative to $B^9$ in each such class. Undoing the normalization, the Chinese remainder theorem gives

$$
\frac{1}{H^9}
 \sum_{h\ \mathrm{in\ cell}}\prod_i\Lambda'(L_i(h))
=\left(\prod_{\ell\le w}\beta_\ell\right)
 \big(1+O(\epsilon_{r,C,\delta}(w))+o_{T\to\infty;r,C,\delta,w}(1)\big).
\tag{6}
$$

Indeed $H^9=W^9B^9$, and the proportion of admissible $b$ equals $\prod_{\ell\le w}(1-1/\ell)^r\beta_\ell$. The bounded partial products in (3) keep the absolute error under control as $w$ increases. Throughout the window $L_i(h)=\mu_i L+O_{r,C}(\sqrt T)$, so dividing (6) by $D_r(L)$ converts the weights to counts with relative error $o_{r,C}(1)$.

### Gaussian normalization and the tails

Write $G_L(h)$ for the normalized MMR Gaussian main term for $h$ with $3\nmid L_1(h)$, so the individual prime mass is $G_L(h)+O_\varepsilon(T^{-5+\varepsilon})$ after division by $\pi(x)$. Across each of the above cells the ratio of largest to smallest $G_L$ is $1+O_C(\delta)$ for $\delta$ sufficiently small in terms of $C$. This follows by differentiating the quadratic logarithm in the scaled coordinates $(h-L{\bf1}/10)/\sqrt L$. Exactly $2H^9/3$ histograms per cell satisfy $3\nmid L_1(h)$, since $3\mid H$ and the coefficient of $h_1$ in $L_1(h)$ is 1. All the prime-tested histograms counted in (6) satisfy this condition, since $L_1(h)>3$. Thus the ratio of their Gaussian-weighted count to the weighted count of all admissible histograms in that cell is, after multiplication by $D_r(L)$,

$$
\frac32\prod_{\ell\le w}\beta_\ell
\left(1+O_C(\delta)+O(\epsilon_{r,C,\delta}(w))+o_{T\to\infty;r,C,\delta,w}(1)\right).
\tag{7}
$$

Summing (7) over the window preserves these error bounds. The total local-limit error inside the window is $O_{r,C,\varepsilon}(T^{-1/2+\varepsilon})$, by its $O_C(T^{9/2})$ histogram points. This is negligible even after multiplication by $D_r(L)$.

For the baseline, the prime mass of the central window is $1-O(e^{-c C^2})-o_{T\to\infty;C}(1)$. One way to see this is to sum the local limit law first in a cube of radius $C_0\sqrt{T\log T}$. Outside that cube the bounded-sum concentration inequality applied to $N+1$ uniform decimal digits gives total mass $o(1)$ even after comparison to primes, by taking $C_0$ sufficiently large; padding with leading zeros leaves the nine prescribed counts unchanged. In this larger cube the sum of local errors is $O_\varepsilon(T^{-1/2+\varepsilon}(\log T)^{9/2})$. The Gaussian mass beyond the radius $C\sqrt L$ is $O(e^{-c C^2})$ by a Gaussian lattice sum.

For the prime-restricted tail the factor $1/D_r(L)$ must also be saved. The translated-box upper sieve in the companion note gives, for fixed $C$ and all sufficiently large $x$,

$$
\#\{p\le x:S_i(p)\ \text{all prime},\
  \|h(p)-L{\bf1}/10\|_\infty\ge C\sqrt L\}
\ll_r e^{-c_r C^2}\,\frac{\pi(x)}{(\log L)^r}.
$$

Here the fixed vectors of coefficients are primitive and pairwise nonproportional, the hypotheses of that sieve. In particular the same estimate with $C=0$ gives a bound for all widths. [Uniform upper sieve and Gaussian tail](upper-sieve-digit-powers.md)

For a prescribed tolerance, choose $C$ large to bound the tails, then $\delta$ small to bound the weight variation, then $w$ large to control the transfer error and the tail of the product (3). Finally let $T$ be sufficiently large for all those fixed parameters. This proves (4). The argument gives a tolerance-dependent exceptional set and supplies no rate for a decreasing tolerance when $r>9$.

### All-threshold reciprocal sum

By partial summation the tail equals $-P_r(y)/y+\int_y^\infty P_r(u)\,du/u^2$; convergence follows from the all-width upper estimate for $r\ge2$. The boundary term is $O(1/\log y)$. Write $v=\log_{10}u$, so the prime number theorem gives $\pi(u)\,du/u^2=(1+o(1))\,dv/v$, uniformly as $u\ge y\to\infty$. Also $D_r(v)=(1+O_r(1/\log v))(\log v)^r$. In a block $T\le v\le2T$ the union of bad width intervals has length $o_{r,\eta}(T)$, and the all-width upper bound shows that its share of this integral is $o_{r,\eta}((\log T)^{-r})$. This estimate also applies to an initial partial block by domination. Summing from $T\asymp \log y$ to infinity bounds the accumulated bad-width contribution by $o_{r,\eta}((\log\log y)^{1-r})$. On the remaining intervals (4) bounds the coefficient between $K_r-\eta$ and $K_r+\eta$. Integration of $dv/(v(\log v)^r)$ and then passage to $\eta\downarrow0$ prove (5).
