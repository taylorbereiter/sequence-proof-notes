# Counting simultaneous prime digit-power sums

For a decimal integer $n$, put $S_k(n)=\sum_d d^k h_d(n)$, where $h_d(n)$ is the number of occurrences of digit $d$ and $1\le d\le9$. Infinitely many primes $p$ have **all nine numbers $S_1(p),\ldots,S_9(p)$ prime**. More precisely, uniformly across a set of decimal decades of natural density one, for every $1\le r\le9$ the number $P_r(x)$ of primes passing the first $r$ tests satisfies
$$
 P_r(x)\sim K_r\,\frac{\pi(x)}{\prod_{i=1}^r\log(\mu_i\log_{10}x)},\qquad
 \mu_i=\frac1{10}\sum_{d=1}^9d^i,\qquad
 K_r=\frac32\prod_{\ell\le r,\ \ell\ {\rm prime}}
        \left(\frac{\ell}{\ell-1}\right)^{r-\ell+1}.
$$
For $r\ge2$ the reciprocal tail has an equivalent at every real threshold $y\to\infty$:
$$
\sum_{\substack{p>y\\ S_1(p),\ldots,S_r(p)\ {\rm prime}}}\frac1p
\sim \frac{K_r}{r-1}(\log\log y)^{1-r}.
$$
All unmarked logarithms are natural. For the three-power sequence A176179 the constant in the count is 9, and for the four-power sequence A176196 it is 27. Michel Lagneau submitted those entries in 2010. The entries cite work by Charles W. Trigg and Mike Mudge and give previously computed terms. The assertions here concern their asymptotic counts. [Three powers](https://oeis.org/A176179) · [Four powers](https://oeis.org/A176196)

For the two tests $S_1,S_3$ in Greathouse’s 2010 conjecture the corresponding constant is $9/2$. Given that $S_3(p)$ is prime, the proportion with $S_1(p)$ prime is thus asymptotic to $3/\log(4.5\log_{10}x)$ in almost all decades. The earlier proof gave the zero limit for all $x$, a uniform upper bound and the order of magnitude in almost all decades. Harman and vibefrtz studied prime values and iterates of one digital statistic. Here the tests are independent linear forms on the same digit histogram. The proof uses the multivariate local limit theorem of Martin, Mauduit and Rivat and an almost-all short-interval theorem of Koukoulopoulos. [Greathouse’s original comment](https://oeis.org/A091366) · [Earlier conditional bound](conditional-digit-primes.md) · [Harman](https://cs.uwaterloo.ca/journals/JIS/VOL15/Harman/harman2.html) · [vibefrtz](https://doi.org/10.5281/zenodo.22093371)

## Independent digital statistics

Let $A$ be a fixed $r$-by-9 matrix of nonnegative integers with row rank $r\ge1$. For $h=(h_1,\dots,h_9)$ let $g_i(h)=(Ah)_i$, $\mu_i=\sum_d A_{id}/10>0$, and $S(h)=\sum d h_d$. Write $P_A(x)$ for the number of primes $p\le x$ with every $g_i(h(p))$ prime. Complete $A$ by coordinate rows to an invertible integer matrix $D$ of size nine; rational invertibility suffices. Set $m=9|\det D|$. For a vector $h$ uniform modulo $m$ define
$$
 K_A=\left(\frac m{\varphi(m)}\right)^r
 \Pr\big(\gcd(g_i(h),m)=1\ {\rm for\ all}\ i\ \big|\ \gcd(S(h),9)=1\big).
$$
For every fixed $J>0$, all but $O_{A,J}(T/(\log T)^J)$ integers $N\in[T,2T]$ satisfy, uniformly for $10^N\le x\le 10^{N+1}$ and $L=\log_{10}x$,
$$
 \frac{P_A(x)}{\pi(x)}
 =\frac{K_A+O_{A,J}((\log T)^{-J})}
        {\prod_{i=1}^r\log(\mu_i L)}. \tag{1}
$$
The conditional probability allows for fixed divisors and can vanish. For $r\ge2$ the reciprocal tail then equals
$$
 \left(\frac{K_A}{r-1}+o(1)\right)(\log\log y)^{1-r}. \tag{2}
$$
For $K_A>0$, (1) gives $P_A(x)=x^{1-o(1)}$ at all real $x\to\infty$ by monotonicity and the existence of a good integer width in $[L-o(L),L]$.

### Concentration and the local count

Fix a large dyadic range $T\le N\le2T$. Martin, Mauduit and Rivat, Theorem 2.3 with all nine nonzero digits prescribed, gives the mass of an individual histogram $h$ divided by $\pi(x)$. For $\gcd(S(h),9)=1$ and $h$ in the central region this is
$$
 W_L(h)+O_\varepsilon(T^{-5+\varepsilon}),\qquad
 W_L(h)=c_{10}L^{-9/2}
 \exp\!\left(-\tfrac12 Q((h-L{\bf1}/10)/\sqrt L)\right),
$$
where $c_{10}>0$ and $Q$ is a fixed positive quadratic form. We used the prime number theorem with its classical error in fixed progressions modulo 9 to replace $\pi(x;S(h),9)/\pi(x)$ by $1/6$. Every prime contributing to a histogram with $\gcd(S(h),9)>1$ equals 3. The local error is uniform in the nine counts, an important feature when summing near the edges of the region. [Martin, Mauduit and Rivat, Theorem 2.3 and (7)–(8)](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=5)

Use $z=Dh$ as coordinates. Take a box centered, up to bounded rounding, at $D(N{\bf1}/10)$, with side radii at least $C\sqrt{T\log T}$ and at most twice this value. The fixed constant $C$ can be chosen so that the fraction of primes outside is $O(T^{-2})$. Indeed, pad every integer below $x$ to $N+1$ places and compare with all $10^{N+1}$ uniform words. Each coordinate of $z$ is a sum of $N+1$ independent bounded digit contributions in the uniform model. Its mean differs from the box center by $O_A(1)$. The elementary bounded-sum exponential inequality and a union bound give a tail $O(T^{-4})$ after increasing $C$. Since $10^{N+1}/\pi(x)=O(T)$, this suffices. An exact power of ten at the upper endpoint is composite. Padding leaves all nine counts unchanged.

Inside this box, $h=L{\bf1}/10+O_A(\sqrt{T\log T})$ componentwise. All integral preimages have positive coordinates and have sum strictly smaller than the width for large $T$. There are $O_A((T\log T)^{9/2})$ possible histograms. Taking $\varepsilon=1/8$, the sum of the local errors is $O_A(T^{-1/4})$ for large $T$. It remains to compare Gaussian-weighted lattice points in a box with and without the prime restrictions.

### Small boxes in which primes are equidistributed

Take $H=\lfloor\sqrt T/(\log T)^B\rfloor$, with fixed $B>J+3$. Tile the preceding region by Cartesian cells of integer side length $H$, taking consecutive half-open intervals anchored at the integer parts of the center coordinates. Enlarge the region by at most one cell on each face so it is exactly tiled. On a cell the relative variation of $W_L(D^{-1}z)$ is $1+O_A((\log T)^{1/2-B})$ by the quadratic formula for its logarithm. The region contains $O_A((\log T)^{9(B+1/2)})$ cells.

For all but $O_{A,J}(T/(\log T)^J)$ sampled widths, each prime-tested coordinate interval $I=(a,a+H]$ in this tiling satisfies in every reduced class $b\bmod m$
$$
 \#\{q\in I:q\ {\rm prime},\ q\equiv b\bmod m\}
 =\frac{H}{\varphi(m)\log(\mu_i L)}
        (1+O_{A,J}((\log T)^{-J})). \tag{3}
$$
To verify the simultaneous assertion, use Koukoulopoulos’s Theorem 1.1 with its unconditional zero-density exponent, fixed upper modulus bound $m$, and $X\asymp_A T$. Its integral of the maximum error in the logarithmically weighted prime count is $O_U(HX/(\log X)^U)$ for arbitrarily large fixed $U$. The hypothesis $m^2\le H/X^{1/6+\eta}$ holds for small fixed $\eta>0$. Integer $H$ makes the weighted count constant on each interval of starting points $[a,a+1)$. Markov's inequality therefore bounds the number of integer starts failing a relative $(\log T)^{-J}$ bound by $O_{A,J,U}(T/(\log T)^{U-J})$. All starts lie in a fixed number of dyadic ranges. For fixed coordinate $i$ and cell offset $k$, the starting point $\lfloor\mu_i N\rfloor+kH$ has bounded multiplicity as $N$ varies, since $\mu_i>0$. There are only $O_A((\log T)^{B+1/2})$ offsets per coordinate. Taking $U$ sufficiently large gives the claimed exceptional count. Replacing $\log q$ by $\log(\mu_i L)$ costs relative $O_A(\sqrt{\log T/T})$ throughout the region. Class counts on unchecked integer axes are simply $H/m+O(1)$. [Koukoulopoulos, *Primes in short arithmetic progressions*, Theorem 1.1 and equation (1.2)](https://arxiv.org/pdf/1405.6592#page=2)

### Residues and the constant

The condition that $h=D^{-1}z$ be integral and that $\gcd(S(h),9)=1$ depends only on $z\bmod m$, because $D^{-1}m\mathbb Z^9\subseteq9\mathbb Z^9$. Let $R$ be the admissible set of residues and let $R'$ be its subset whose first $r$ entries are all units modulo $m$. In the central region all tested values exceed $m$. In a good cell the baseline count is $|R|(H/m)^9(1+O_A(1/H))$. For the prime-restricted count, (3) and independence of the axes of the Cartesian cell give
$$
 |R'|\,\frac{H^9}{\varphi(m)^r m^{9-r}\prod_i\log(\mu_i L)}
       (1+O_{A,J}((\log T)^{-J})).
$$
Each fiber of the homomorphism $h\mapsto Dh\bmod m$ in its image has the same size. Its admissible fibers are exactly the classes in $R$. Thus $|R'|/|R|$ is the conditional probability in the statement. The cell ratio has the same factor $K_A$ everywhere. The slow relative variation of $W_L$ transfers this comparison to the weighted sums. The baseline weighted sum is $1+O_A(T^{-1/4})$ by the local count and the tails already bounded. The same absolute error bounds the prime-restricted tails and local errors; it is smaller than any fixed negative power of $\log T$. This proves (1), including the case $R'=\varnothing$. It also shows that any permissible completion $D$ gives the same constant.

### Reciprocal sums

Partial summation writes the tail as $-P_A(y)/y+\int_y^\infty P_A(u)\,du/u^2$, provided $P_A(u)/u\to0$; this follows from $P_A\le\pi$. Convergence of the integral follows from the ensuing bounds. The boundary term is $O(1/\log y)$. In the integral set $v=\log_{10}u$, so that the prime number theorem supplies $dv/v$ in place of $\pi(u)du/u^2$ with negligible error. On good width intervals the prime proportion is $(K_A+o(1))/(\log v)^r$ uniformly. In each dyadic block $T\le v\le2T$, bad widths cost at most $O_{A,J}((\log T)^{-J})$ even using the trivial prime proportion one. Summing such blocks from $T\asymp\log y$ to infinity costs $O_{A,J}((\log\log y)^{1-J})$. Choose $J>r+1$. Integration of $dv/(v(\log v)^r)$ proves (2).

## Evaluating the local factors

For the power rows $A_{id}=d^i$, $1\le i\le r$, take the first $r$ digit columns as pivots. Their determinant is $\prod_{j=1}^r j!$ by the Vandermonde formula. The primes to consider in $m$ are thus 3 and those at most $r$. For any such prime $\ell$, the powers on the nonzero residues repeat with period $\ell-1$. The first $\min(r,\ell-1)$ rows are independent over $\mathbb F_\ell$: on that many distinct nonzero digit residues the appropriate minor is a nonsingular Vandermonde times nonzero column factors. The linear forms with these distinct exponents are uniformly and independently distributed in $\mathbb F_\ell$ under uniform digit counts. The probability that all $r$ avoid zero is $(1-1/\ell)^{\min(r,\ell-1)}$. At $\ell=3$ the ordinary digit sum is among the tested forms, so conditioning on its being a unit multiplies that probability by $3/2$. The Chinese remainder theorem yields the stated $K_r$.

For the rows $d,d^3$, choosing digit columns 1 and 2 gives determinant 6. Both forms coincide modulo 2 and modulo 3. At 2 the normalized factor is 2; at 3 the conditioning guarantees both are units and the normalized factor is $9/4$. Each form individually has constant $3/2$, since it is uniform and agrees with the ordinary digit sum modulo 3. This gives the conditional equivalent above.

The same theorem counts primes in which **each of the nine nonzero digits occurs a prime number of times**. In this case $D$ can be the identity. Conditional on all nine coordinates being units modulo 3, the six digits not divisible by 3 contribute independent uniform signs to $S\bmod3$. A nontrivial cubic-root character has mean $-1/2$ on a random sign. Character orthogonality therefore gives $\Pr(3\nmid S)=(2/3)(1-(-1/2)^6)$. Dividing by the unconditional $2/3$ gives $K_A=63/64$.

## The corresponding square and fourth-power observations

For each fixed $k\ge2$, among primes for which $S_k(p)$ is prime, the proportion with $S_1(p)$ prime is $O_k(1/\log L)$ at every sufficiently large $x$. This addresses the same pattern that Chuck Seggelin observed in the square and fourth-power sequences. Among the first 10,000 primes the respective proportions are $1558/1918$ and $654/760$. The square entry labels 1,558 as the total with prime square sum. That number counts the primes passing both tests; the other 360 bring the square-sum total to 1,918. In both cases the conditional proportion is asymptotic to $3/\log(4.5L)$ on almost every decimal decade. [Square-power observation](https://oeis.org/A091362) · [Fourth-power observation](https://oeis.org/A091368)

Here are the changes to the [all-cutoff cubic proof](conditional-digit-primes.md). For the denominator use its balanced histogram with $D=\sum_{d=1}^9 d^k$. This is divisible by 3: reduce the digits in three complete sets of residues modulo 3. The ordinary sum $45j+b$ is thus congruent modulo 3 to the chosen prime value $Dj+b$, where $j,b$ are quotient and remainder. The same short-prime-interval theorem gives the lower bound $x\exp(-O_k(L^{2/3}))$. In the exponential sum for fixing $S_k$ and twisting $S_1$ by a nontrivial frequency $a/m$, put $b_k=2^k-2$. The two terms in the Fourier saving include $\|9(t+a/m)\|^2+\|b_k t\|^2$. The combination $b_k\,9(t+a/m)-9b_k t=9b_k a/m$ has distance at least $1/m$ to an integer if $\gcd(m,9b_k)=1$. Cauchy's inequality gives a saving parameter at least $1/((b_k^2+81)m^2)$. Sum over the $O_k(L)$ possible conditioning values and apply the same squarefree-modulus sieve, omitting the fixed prime divisors of $9b_k$. Its denominator is still $\gg_k\log L$, proving the bound.

For $k=2,4$, the rows $d,d^k$ coincide modulo 2 and are independent modulo 3. They are independent at all primes larger than 3 except potentially 7 for $k=4$ (use the first two columns), and the digit 3 distinguishes the fourth and first rows modulo 7. Thus each pair constant is 3, while the independent scalar $d^k$ has constant 1 under the original prime condition. Taking the ratio in (1) gives the two equivalents.

The finite checks compare sequence values, digit statistics and prime residue factors. A separate proof treats an arbitrary fixed number of power sums. [Reproducible checker](check_simultaneous_digit_primes.py) · [Arbitrarily many powers](arbitrarily-many-prime-digit-powers.md)
