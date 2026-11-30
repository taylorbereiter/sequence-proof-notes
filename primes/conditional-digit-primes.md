# Prime digit sums among primes with prime sums of digit cubes

For a positive integer $n$ with decimal digits $d_i$, put $S(n)=\sum_i d_i$ and $C(n)=\sum_i d_i^3$. Let $A_C(x)$ count primes $p\le x$ with $C(p)$ prime, define $A_S(x)$ analogously, and let $B(x)$ count primes meeting both conditions. In 2010 Charles R. Greathouse IV conjectured that $B(x)/A_C(x)$ tends to zero. Chuck Seggelin introduced the underlying sequence in 2004. [Original conjecture, A091366](https://oeis.org/A091366) · [Complementary sequence, A091365](https://oeis.org/A091365)

**Theorem.** Write $L=\log_{10}x$. For all sufficiently large $x$,
$$
B(x)\ll \frac{\min(A_C(x),A_S(x))}{\log L}
       \ll \frac{\pi(x)}{(\log L)^2}.
$$
The exceptions in Greathouse's conjecture are infinite. In fact for a set of positive integer widths $N$ of natural density one,
$$
B(10^N)\asymp\frac{\pi(10^N)}{(\log N)^2}.
$$
In particular $B(x)=x^{1-o(1)}$ as $x\to\infty$. Under either prime condition, the number of distinct prime factors of the other digit statistic also satisfies an Erdős–Kac limit law.

The separate one-statistic estimates have precedents. Harman studied primes with prime digit sum, and vibefrtz gives a one-statistic upper bound, infinitude and normal-order results for strongly additive digital functions, including $C$. Our joint and conditional assertions use published estimates for the *vector* of decimal digit counts. The registry statement associated with A091366 asks whether $A_C(x)/\pi(x)\to0$. The original OEIS question has numerator $B(x)$ and denominator $A_C(x)$. [Harman](https://cs.uwaterloo.ca/journals/JIS/VOL15/Harman/harman2.html) · [vibefrtz, 2026](https://doi.org/10.5281/zenodo.22093371) · [Registry statement](https://github.com/lefttosolve2/open-math-agents/pull/12128)

## 1. A lower bound for the conditioning populations

We use two results of Martin, Mauduit and Rivat (MMR). Their Theorem 2.3, applied to all nine nonzero digits at $x=10^N$, gives
$$
\#\{p\le10^N:|p|_d=h_d,\ 1\le d\le9\}
\gg_K \pi(10^N)N^{-9/2}
$$
whenever the integer counts satisfy $|h_d-N/10|\le K\sqrt N$ and $\gcd(\sum d h_d,9)=1$, for all sufficiently large $N$ and fixed $K$. Here $|p|_d$ counts occurrences of $d$. The Gaussian in the theorem is bounded below on this box, and the prime number theorem in the six reduced classes modulo 9 supplies the prime-counting factor. Specifying only nonzero digits allows leading zero padding. [MMR, Theorem 2.3, formula (7)](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=6)

Take $g(d)=d^3$ or $d$, and let $D=\sum_{d=1}^9g(d)$, equal to 2025 or 45. Baker, Harman and Pintz give a prime $Q$ below $D(L-D-1)/10$ and within $O(L^{0.525})$ of it. Write $Q=Dk+r$ with $0\le r<D$. Take $N=10k+D$, $h_1=k+r$ and $h_d=k$ for $2\le d\le9$. The padded zero count is $k+D-r$. Thus $N\le L$, $L-N=O(L^{0.525})$, all counts are $N/10+O(D)$, and $\sum g(d)h_d=Q$. The ordinary digit sum $45k+r$ is congruent to $Q$ modulo 9 because $9\mid D-45$. Consequently it is coprime to 9 for large $L$. The histogram estimate gives, for either conditioning event,
$$
A_g(x)\ge x\exp(-O(L^{2/3})).
$$
[Baker, Harman and Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)

## 2. A Fourier estimate under the prime condition

Write $e(u)=\exp(2\pi i u)$ and let $\|u\|$ be the distance to the nearest integer. MMR Proposition 3.1 gives
$$
\left|\sum_{p\le x} e\!\left(\sum_{d=1}^9\alpha_d |p|_d\right)\right|
\ll x(\log x)^3 e^{-cL\tau},\quad
\tau=\|9\alpha_1\|^2+\sum_{d=2}^9\|\alpha_d-d\alpha_1\|^2 .
$$
Fix $1\le j<m$, $\gcd(m,6)=1$. Conditioning on $C$, put $\alpha_d=td^3+jd/m$. Then $\tau\ge\|9(t+j/m)\|^2+\|6t\|^2\ge1/(13m^2)$. Indeed $2\cdot9(t+j/m)-3\cdot6t=18j/m$, whose distance to an integer is at least $1/m$, and $2^2+3^2=13$. In the reverse direction use $\alpha_d=td+jd^3/m$, when the $d=2$ term gives $\tau\ge\|6j/m\|^2\ge1/m^2$. [MMR, Proposition 3.1](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=9)

Integration in $0\le t\le1$ against $e(-tv)$ selects a prescribed value $v$ of the conditioning statistic. Sum over its prime values, of which there are at most $729(L+1)$. Divide by the lower bound of §1. For $m\le L^{1/8}$ the saving in the numerator is $\exp(-c L^{3/4})$, which absorbs the denominator loss and logarithms. Uniformly for all these $m,j$, the resulting probability measure satisfies
$$
|\mathbb E e(jU/m)|\le \exp(-c' L^{3/4}),
$$
where $U=S(p)$ under the uniform measure on primes counted by $A_C(x)$, or $U=C(p)$ under $A_S(x)$. This holds also without conditioning, under the uniform measure on all primes $p\le x$, for $U=S$ or $C$. For the latter assertion simply take $t=0$ in the corresponding twist and divide by $\pi(x)$. Fourier inversion gives $\Pr(U\equiv a\bmod m)=1/m+O(\exp(-c' L^{3/4}))$ for each residue.

## 3. Sieving the other statistic

Let $z=L^{1/32}$, and sum over squarefree $d\le z$ coprime to 6, including 1. Using the Möbius and Euler functions, put
$$
c_d(u)=\sum_{\substack{a\bmod d\$a,d)=1}}e(au/d),\qquad
V(u)=\sum_d\frac{\mu(d)c_d(u)}{\varphi(d)},\qquad
G=\sum_d\frac1{\varphi(d)} .
$$
Here the inner sum runs over the reduced residue classes modulo $d$, with $c_1=1$. If $u$ is prime and exceeds $z$, $c_d(u)=\mu(d)$ and $V(u)=G$. For each distinct pair of reduced frequencies $a/d,b/e$ their difference has a nontrivial denominator dividing $de\le z^2$. Section 2 therefore gives
$$
\mathbb E|V(U)|^2=G+O(z^2\exp(-c' L^{3/4})).
$$
Indeed identical frequencies contribute exactly $G$, and the absolute coefficients of all frequencies sum to at most $z$. Also $G\gg\log z$ by partial summation, since the squarefree integers coprime to 6 have positive density and $\varphi(d)\le d$. Markov's inequality bounds $\Pr(U\text{ prime},U>z)$ by $O(1/\log L)$.

When $U\le z$, the original prime has $S(p)\le z$ since $S(p)\le C(p)$. By padding to $\lfloor L\rfloor+1$ digits and counting nonnegative vectors of sum at most $\lfloor z\rfloor$, there are at most $\binom{\lfloor L\rfloor+1+\lfloor z\rfloor}{\lfloor z\rfloor}=\exp(o(L))$ such integers. Section 1 makes their conditional probability exponentially small. Applying this sieve under each of the two conditional measures and the unconditional measure proves both upper bounds.

## 4. Simultaneous prime values

For $T\le N\le2T$ take $H=\lfloor\sqrt T\rfloor$. For each $\alpha\in\{4.5,202.5\}$, all but $o(T)$ integer widths have $\gg H/\log T$ primes congruent to 1 modulo 6 in $(\lfloor\alpha N\rfloor,\lfloor\alpha N\rfloor+H]$. Apply Koukoulopoulos’s Theorem 1.3 with modulus bound $Q=6$ and $X=406T$. For fixed small positive $\varepsilon$, its hypothesis $36\le H/X^{1/15+\varepsilon}$ holds for large $T$. For each fixed $A>0$, only $O_A(T/(\log T)^A)$ starting integers up to $X$ can fail the theorem's lower bound for the logarithmically weighted prime count in class 1 modulo 6. The starts $\lfloor\alpha N\rfloor$ are distinct for each $\alpha$, and each prime in either interval has logarithm $O(\log T)$. The two conclusions hold together for all but $o(T)$ widths. [Koukoulopoulos, *Primes in short arithmetic progressions*, Theorem 1.3](https://arxiv.org/pdf/1405.6592#page=3)

For each good $N$ choose primes $s,v$ from the intervals for $4.5N,202.5N$, respectively. Choose independently seven integer counts $h_3,\dots,h_9$ in $[N/10,N/10+\sqrt N]$, and set
$$
h_2=\frac{v-s-\sum_{d=3}^9(d^3-d)h_d}{6},\qquad
h_1=s-\sum_{d=2}^9d h_d,\qquad h_0=N-\sum_{d=1}^9h_d.
$$
Since $v\equiv s\bmod6$ and $6\mid d^3-d$, these are integers. Subtracting their central values at $s=4.5N$, $v=202.5N$, $h_d=N/10$ shows $h_i=N/10+O(\sqrt N)$ for every $i$. In particular all are nonnegative for large $N$. The digit sum $s$ is prime and exceeds 3, so the histogram is admissible modulo 9. Each choice supplies $\gg \pi(10^N)N^{-9/2}$ primes by §1. Distinct choices give different histograms since the histogram recovers both prime values and the seven free counts. There are $\gg N/(\log N)^2$ pairs and $\gg N^{7/2}$ histograms per pair. Multiplication gives the claimed lower bound. The dyadic exception estimate implies natural density one by summing dyadic ranges.

For any large real $L$, the largest good width at most $L$ is $L-o(L)$, since a gap of fixed relative length contradicts density one. Monotonicity of $B$ now gives $B(x)=x^{1-o(1)}$. Thus the limiting proportion is zero even though there are infinitely many primes satisfying both digit conditions.

## 5. Number of distinct prime factors under conditioning

Let $M=\log\log L$. Under either conditional measure from §2, $(\omega(U)-M)/\sqrt M$ converges in distribution to the standard normal law. Here $\omega$ counts distinct prime factors. To prove this, set $Y=\exp((\log L)/M^{1/4})$ and count only prime divisors $5\le q\le Y$ at first. For each fixed moment order $k$, products of at most $k$ of these primes are below $L^{1/8}$ for sufficiently large $L$. Section 2 identifies every joint divisibility probability with the corresponding probability for independent Bernoulli variables of means $1/q$, with error $O(\exp(-c'L^{3/4}))$. Repetitions only reduce the number of distinct divisors. Expanding the moments therefore introduces at most $O_k((Y+M)^k\exp(-c'L^{3/4}))$ error, also after centering.

In the independent model, the mean and variance are both $\log\log Y+O(1)=M+O(\log M)$, by the prime reciprocal sum. For each fixed order $k\ge3$ the cumulant is $O_k(M)$, since a Bernoulli cumulant of fixed order is $O_k(1/q)$. After division by the standard deviation these higher cumulants tend to zero. The centered normalized moments consequently converge to the Gaussian moments, which determine the normal law. Finally $U\le729(L+1)$, so the missing primes $>Y$ contribute at most $\log(729(L+1))/\log Y=O(M^{1/4})$ factors, and 2 and 3 contribute at most two. Both corrections vanish on the $\sqrt M$ scale.

Among the first 10,000 primes, 2,327 have prime digit-cube sum. Of these, 1,969 have prime digit sum and 358 have composite digit sum. The observed proportion is about 84.6% in this sample, which helps explain the original disagreement about its limit. The finite checks exercise the counting definitions, histogram identities and sieve calculations. The analytic estimates used in the infinite proof are the published theorems cited above. [Reproduction script](check_conditional_digit_primes.py)
