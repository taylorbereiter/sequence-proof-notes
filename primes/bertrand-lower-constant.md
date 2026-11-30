# The twelve published decimals of the lower Bertrand prime constant

Let $b_1=2$ and let $b_{n+1}$ be the largest prime less than $2b_n$. Thomas Ordowski recorded the numerical value $0.303976447924\ldots$ for $B=\lim_{n\to\infty}b_n/2^n$ in 2015. The normalized terms decrease, and we give unconditional bounds proving all twelve displayed digits. The companion manuscript proves the related ratio conjecture for the two Bertrand prime sequences. [OEIS A006992](https://oeis.org/A006992) · [Ratio proof](bertrand-prime-ratio.md)

**Theorem.** $0.303976447924<B<0.303976447925$.

The exact computation in the companion manuscript gives $b_{52}=1368988217600167$. Since $b_{n+1}<2b_n$, the fraction $b_{52}/2^{52}$ bounds $B$ from above. To bound it from below we construct a finite sequence of primes $q_n$ satisfying $q_{52}=b_{52}$ and $q_{n-1}<q_n<2q_{n-1}$ up to $n=340$. Induction gives $q_n\le b_n$. The induction only requires that the displayed comparison term be prime and lie in that interval.

For each $n>52$ the checker uses the residue class $1\bmod 2^{\max(1,n-68)}$. It searches downward from $2q_{n-1}$ and accepts a prime through an exact multiplicative-order test using a recursively verified factorization of $q_n-1$. The residue class keeps its odd part small. The final comparison prime is

```text
680829650983769989341691022421579469358698631757141531792958253406241484502174411700490105076873953281
```

Use row 5 in Table 1 of Axler's Theorem 1. For each $x\ge246782656239427$ it gives a prime in $(x,x(1+c/\log^5x)]$, where $c=46^5/(1597530000000-1)<13/100000$. As in the ratio proof, applying the result at $2b_n/(1+c/\log^5 b_n)$ shows $b_{n+1}>2b_n/(1+c/\log^5 b_n)$ for $n\ge340$. Both that starting point and $b_n$ exceed the theorem's threshold. [Axler, Theorem 1 and Table 1](https://math.colgate.edu/~integers/y34/y34.pdf#page=2)

The exact check $(11/4)^{225}<q_{340}$ and the elementary bound $e<11/4$ give $\log b_{340}>225$. As $b_{n+1}>(3/2)b_n$ from this point and $\log(3/2)>2/5$, integral comparison bounds the logarithmic loss of the normalized sequence by

$$
 c\sum_{j\ge0}(225+2j/5)^{-5}
 \le c\left(225^{-5}+\frac{5}{8\cdot225^4}\right)=E .
$$

Thus

$$
 \frac{q_{340}}{2^{340}}(1-E)\le B\le \frac{b_{52}}{2^{52}},
$$

using $e^{-s}\ge1-s$. Exact rational comparison of these two endpoints with the stated decimals proves the theorem. [Reproducible prime-chain and bound verifier](check_bertrand_lower_constant.py)
