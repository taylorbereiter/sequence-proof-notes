# How many primes lie between consecutive cubes?

For every positive integer $n$, let $C(n)$ count the primes strictly between $n^3$ and $(n+1)^3$. Assuming the classical Riemann hypothesis, $C(n)\ge\max(4,2n+1)$ for every $n$. In fact, $C(n)>n^2/(3\log(n+1))$ for $n\ge100$. Cino Hilliard proposed the four-prime bound in January 2003. The linear lower bound also appears on the Prime Cubes problem page. [Hilliard's conjecture, OEIS A060199](https://oeis.org/A060199) · [Prime Cubes](https://www.mathaddict.net/primecubes.htm)

**Proof.** Write $\pi(x)$ for the prime-counting function and $\operatorname{li}(x)$ for the logarithmic integral. Schoenfeld's Corollary 1, equation (6.18), gives $|\pi(x)-\operatorname{li}(x)|<\sqrt{x}\log x/(8\pi)$ for $x\ge2657$ on the classical Riemann hypothesis. Both cube endpoints exceed this threshold for $n\ge100$. The upper endpoint is composite, so the difference of the two prime counts gives precisely the open-interval count. [Schoenfeld, 1976](https://doi.org/10.1090/S0025-5718-1976-0457374-X)

Set $L=\log(n+1)$. Throughout the interval, $1/\log x\ge1/(3L)$. Its length exceeds $3n^2$, so the logarithmic-integral difference exceeds $n^2/L$. Bounding both endpoint errors by the larger one gives

$$
C(n)>\frac{n^2}{L}-\frac{3}{4\pi}(n+1)^{3/2}L.
$$

The ratio of the second term to the first is
$$
R(n)=\frac{3}{4\pi}\left(1+\frac1n\right)^{3/2}
       \frac{\log^2(n+1)}{\sqrt n}.
$$
Both nonconstant factors decrease for $n\ge100$. Indeed, the logarithmic derivative of the last one is $2/((n+1)\log(n+1))-1/(2n)<0$, since $\log(n+1)>4$. Using $\pi>3$ and $\log101<5$, we obtain $R(n)<(1/4)(101/100)^2(25/10)<2/3$. Consequently $C(n)>n^2/(3L)$. The function $n/\log(n+1)$ increases for $n>0$ because $\log(n+1)>n/(n+1)$. Its value at 100 exceeds 20, giving $n^2/(3L)> (20/3)n>2n+1$ for every $n\ge100$.

For $1\le n\le99$, an Eratosthenes sieve up to $100^3$ counts every prime in each open interval. The first two counts are 4 and 5. The minimum of $C(n)-(2n+1)$ on this range is 0, reached only at $n=2$, and $C(n)\ge4$ everywhere. The companion program checks each of these assertions.

**Prior work and verification.** Caldwell and Cheng proved in 2005 that, on RH, every pair of consecutive positive cubes contains a prime. Lemmas 4 and 5 of their paper use the same Schoenfeld endpoint difference. The argument here obtains the larger linear bound from that estimate by controlling its error explicitly. Their published theorem already implies A101349, which asks whether a gap between consecutive primes can contain two positive cubes. Two such cubes would contain consecutive cubes with no intervening prime. [Caldwell and Cheng, *Determining Mills' Constant and a Note on Honaker's Problem* (2005)](https://cs.uwaterloo.ca/journals/JIS/VOL8/Caldwell/caldwell78.pdf) · [OEIS A101349](https://oeis.org/A101349)

The finite check uses Python. The analytic proof uses Schoenfeld's Corollary 1 and the classical RH theorem. This manuscript presents a quantitative corollary of published work and supplies no Lean certificate for the cube inequalities. [Python verifier](check_prime_cubes.py) · [Lean FRO and Mathlib Initiative, 21 November 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
