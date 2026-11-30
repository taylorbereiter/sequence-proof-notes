# First and last ties between adjacent almost-prime counts

Let $S_k(x)$ count positive integers at most $x$ with exactly $k$ prime factors, counted with multiplicity. Write $a_k$ for the first positive tie $S_k(x)=S_{k-1}(x)>0$ and $b_k$ for the first integer after which $S_k$ stays strictly ahead, including that integer. These are A125149 and A180126. Charles Greathouse suggested in 2011 that $a_k$ is about $\exp(\exp(k-1))$. His suggestion captures the scale on two logarithms. A constant gives a different answer on one logarithm. [A125149, including Greathouse's comment](https://oeis.org/A125149) · [A180126](https://oeis.org/A180126)

**Theorem.** Uniformly for every positive tie as $k\to\infty$,

$$
 \log\log x=k-\kappa+O(1/k),\qquad
 \kappa=\gamma+\sum_p\left(\log(1-1/p)+\frac1{p-1}\right)=1.03465\ldots .
$$

Consequently $\log a_k/e^{k-1}$ and $\log b_k/e^{k-1}$ both tend to $e^{1-\kappa}<1$. Both $a_k/\exp(\exp(k-1))$ and $b_k/\exp(\exp(k-1))$ tend to zero. The constant is the classical additive constant in the mean of $\Omega(n)$. This result for the two sequences is a deduction from the published distribution theory of Sathe, Selberg, Balazard, Delange and Nicolas. [Balazard's formulas (3), (6), (8) and coefficient lemma, pp. 22–26](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf#page=10) · [Elma and Martin, Remark 1.11, on the mean of $\Omega$](https://doi.org/10.4153/S0008439524000584)

## Locating every possible tie

Take $k\ge2$. A positive tie requires $x\ge2^k$. If $x<3^k$, every integer up to $x$ with $k$ factors is even, and dividing by two injects that rank into rank $k-1$. The injection misses an integer. With $u=x/2^{k-1}\ge2$, Bertrand's postulate gives a prime $q$ in $(u,2u]$ by applying it to $\lfloor u\rfloor$. Then $2^{k-2}q$ lies in $(x/2,x]$ and has exactly $k-1$ factors. Therefore every positive tie has $x\ge3^k$.

Put $L=\log\log x$ and $y=x\,2^{1-k}$. The uniform adjacent-ratio theorem gives

$$
 \frac{S_k(x)}{S_{k-1}(x)}
  \sim \max\left(\frac12,\frac{\log\log y}{k-1}\right)
 \qquad (y\to\infty).
$$

At a tie, $x\ge3^k$ ensures $y\to\infty$ and $\log y$ lies between $(1-\log2/\log3)\log x$ and $\log x$. Hence $\log\log y=L+O(1)$, and the ratio theorem forces $k/L\to1$. This controls ties at all cutoffs, including those that might otherwise precede the central range. [Balazard, equation (8)](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf#page=11)

## The constant at the crossing

For complex $z$ in a fixed disk $|z|\le B<2$ with $B>1$, the Selberg generating formula for $\Omega$ is

$$
 \sum_{n\le x}z^{\Omega(n)}
 =\frac{x}{\log x}\left(e^{Lz}G(z)+O_B((\log x)^{\Re z-1})\right),\qquad
 G(z)=\frac1{\Gamma(z)}\prod_p\frac{(1-1/p)^z}{1-z/p}.
$$

The sign in the last denominator follows from summing the geometric series for prime powers. Here $G(1)=1$ and $G'(1)=\kappa$. For $r=k/L$ near 1, the coefficient lemma for an analytic multiplier gives

$$
 \frac{k!}{L^k}[z^k]e^{Lz}G(z)
  =G(r)-\frac{rG''(r)}{2L}+O(L^{-2}).
$$

The generating formula's error is smaller than this remainder. On $|z|=r$, Cauchy's estimate and Stirling's formula bound its normalized coefficient by $O(\sqrt{k}/\log x)$ after removing $x/\log x$. Both estimates are uniform when $r$ tends to 1. Replacing $k$ by $k-1$ replaces $r$ by $r-1/L$. Division cancels the common second-derivative term to first order and gives

$$
 \frac{S_k(x)}{S_{k-1}(x)}
 =\frac{L}{k}\left(1+\frac{G'(r)}{L G(r)}+O(L^{-2})\right).
$$

At a tie this first gives $k-L=O(1)$ and then $r=1+O(1/L)$. Substitution gives $k=L+\kappa+O(1/L)$, as asserted. The summands defining $\kappa$ are positive. Already the primes 2, 3 and 5 give $\kappa\ge\gamma+7/4+\log(4/15)>1$. [Balazard, the generating and coefficient formulas](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf)

For each fixed $k\ge2$ the difference of counts starts negative at $x=2^{k-1}$ and eventually stays positive by Landau's fixed-rank asymptotic. It changes by at most one at each step. Thus there is a positive tie, and the last nonpositive difference is a tie. The first tie and the last tie plus one are the specified $a_k,b_k$. Adding one has negligible effect on the two logarithms. The proof and its internal check were AI-assisted.
