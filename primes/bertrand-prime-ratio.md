# The limiting ratio of two Bertrand prime sequences

Start two sequences of primes at $u_1=b_1=2$. Let $u_{n+1}$ be the smallest prime strictly above $2u_n$, and let $b_{n+1}$ be the largest prime strictly below $2b_n$. Thomas Ordowski conjectured in 2015 that $u_n/b_n$ tends to a real number beginning with the decimal digits $5.1648264$. [OEIS A055496](https://oeis.org/A055496) · [OEIS A006992](https://oeis.org/A006992)

**Theorem.** The ratios $R_n=u_n/b_n$ increase to a finite limit $R$ satisfying

$$
                  5.1648264069<R<5.1648264086 .
$$

### A bound for the remaining prime gaps

Axler's Theorem 1, row 2 of Table 1, gives a prime in

$$
       \left(x,\ x\left(1+\frac{c}{\log^2 x}\right)\right],
       \qquad c=\frac{46^2}{1\,597\,530\,000\,000-1}<2\cdot 10^{-9},
$$

for every real $x\ge X=684\,943\,746\,324\,434$. All logarithms below are natural. [C. Axler, *Effective estimates for some functions defined over primes*, Integers 24 (2024), A34, Theorem 1 and Table 1](https://math.colgate.edu/~integers/y34/y34.pdf#page=2)

The recurrences give $u_n\ge b_n$ and $R_{n+1}>R_n$. Assume $b_n\ge X$ and put $\delta_n=c/\log^2 b_n$. Applying the prime bound at $x=2u_n$ gives $u_{n+1}\le2u_n(1+\delta_n)$. For the lower sequence take

$$
                    y=\frac{2b_n}{1+\delta_n}.
$$

Here $\delta_n<1/3$, so $y\ge3b_n/2>b_n\ge X$. The result gives a prime $q>y$ with $q\le y(1+c/\log^2 y)\le 2b_n$. Since $2b_n$ is composite, $q<2b_n$, and hence $b_{n+1}\ge q>y$. In particular $b_{n+1}>3b_n/2$. Combining the two prime bounds gives

$$
          0<\log R_{n+1}-\log R_n \le 2\log(1+\delta_n)
          \le \frac{2c}{\log^2 b_n}.
$$

### The finite calculation and the infinite tail

The first 51 steps give

$$
      u_{52}=7\,070\,586\,497\,075\,177,\qquad
      b_{52}=1\,368\,988\,217\,600\,167.
$$

The accompanying Python verifier scans all integers between each doubled term and its first prime in the prescribed direction. It proves primality by trial division for small inputs and by certifying an element of multiplicative order $m-1$ modulo a larger input $m$. For the latter test it recursively verifies the complete factorization of $m-1$. An element of order $m-1$ forces $\varphi(m)\ge m-1$, and hence $m$ is prime. [Exact finite verifier](check_bertrand_ratio.py)

We have $b_{52}>X$ and $\log b_{52}>34$ (indeed $e<11/4$ and $(11/4)^{34}<b_{52}$). Also $\log(3/2)>2/5$, by $\log z>2(z-1)/(z+1)$ for $z>1$. The preceding growth estimate therefore gives $\log b_{52+j}>34+2j/5$ for every $j\ge0$. Integral comparison gives

$$
 \sum_{j\ge0}\frac{1}{(34+2j/5)^2}
 \le\frac{1}{34^2}+\int_0^\infty \frac{dt}{(34+2t/5)^2}
 =\frac{1}{34^2}+\frac{5}{68}<\frac{3}{40}.
$$

Thus the increasing sequence $\log R_n$ is bounded and converges. Its limit satisfies $0<\log(R/R_{52})<3\cdot10^{-10}$. Since $e^z\le1/(1-z)$ for $0\le z<1$,

$$
 \frac{u_{52}}{b_{52}}<R<
 \frac{u_{52}}{b_{52}}\frac{1}{1-3\cdot10^{-10}} .
$$

Comparison of these rational endpoints with the two stated decimals proves the theorem.

### The two normalized sequences

Franklin T. Adams-Watters reported the estimate $u_n/2^n\to1.569985585\ldots$ in 2011. Ordowski listed $b_n/2^n\to0.303976447924\ldots$ in 2015. Both OEIS records have extensive finite tables. [A055496, comments and terms](https://oeis.org/A055496) · [A006992, formulas and terms](https://oeis.org/A006992)

The estimates above also prove that $u_n/2^n$ increases to a finite limit $U$ and $b_n/2^n$ decreases to a positive limit $B$. In each case the total change in its logarithm after step 52 is at most $3/(2\cdot10^{10})$, since each of the two sequences accounts for at most $\delta_n$ per step. Setting $d=3/(2\cdot10^{10})$ gives the rational bounds

$$
 \frac{u_{52}}{2^{52}}<U<\frac{u_{52}}{2^{52}(1-d)},\qquad
 (1-d)\frac{b_{52}}{2^{52}}<B<\frac{b_{52}}{2^{52}}.
$$

In particular $1.5699855853<U<1.5699855856$ and $0.30397644787<B<0.30397644793$. The first enclosure certifies all nine decimal places reported for $U$. A longer chain of comparison primes gives all twelve reported decimal places of $B$. [Twelve-decimal enclosure](bertrand-lower-constant.md)
