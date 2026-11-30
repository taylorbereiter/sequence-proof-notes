# Limits in four arrays of primes

In four arrays defined by Clark Kimberling, a row starts with the smallest prime absent from all earlier rows. Its next entry is the prime immediately below or above $m$ times its current entry, with $m=2$ or $3$. Kimberling conjectured in 2013 that each row $t_1,t_2,\ldots$ has a limit $L=\lim_{k\to\infty}t_k/m^k$ and gave six decimal places for the first four rows of each array. We prove convergence to a **positive** finite limit in every row and certify all sixteen decimal prefixes. [A229607](https://oeis.org/A229607) · [A229608](https://oeis.org/A229608) · [A229609](https://oeis.org/A229609) · [A229610](https://oeis.org/A229610)

Each entry in the table is the lower endpoint $a$ of a proved interval $a<L<a+10^{-6}$.

| Array | Step from $p$ | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---:|---:|---:|---:|
| A229607 | Greatest prime below $2p$ | 0.303976 | 4.249137 | 6.857407 | 12.235210 |
| A229608 | Least prime above $2p$ | 1.569985 | 2.677285 | 8.230592 | 10.709142 |
| A229609 | Greatest prime below $3p$ | 0.431270 | 0.636059 | 3.229697 | 5.015914 |
| A229610 | Least prime above $3p$ | 0.928655 | 1.447047 | 2.038260 | 4.753271 |

## The row limit

Fix an integer $m\ge2$, a prime seed $t_1$, and either choice of direction for the entire row. For a downward row, Bertrand's postulate gives $t_{k+1}>t_k$ since $(t_k,2t_k)$ contains a prime. An upward row is also strictly increasing. Thus $t_k$ eventually exceeds any fixed cutoff.

We use the following unconditional estimate of Axler. For every real $x\ge X=684\,943\,746\,324\,434$ there exists a prime in

$$
 \left(x,x(1+c/\log^2x)\right],\qquad
 c=\frac{46^2}{1\,597\,530\,000\,000-1}<2\cdot10^{-9}.
$$

[Christian Axler, *Effective estimates for some functions defined over primes*, Theorem 1, Table 1, row 2](https://math.colgate.edu/~integers/y34/y34.pdf#page=2)

For $t=t_k\ge X$ put $\delta(t)=c/\log^2t<1/3$. In an upward row the estimate at $x=mt$ gives $mt<t_{k+1}\le mt(1+\delta(t))$. In a downward row, use $y=mt/(1+\delta(t))$ instead. We have $y>3t/2\ge X$ and $y(1+c/\log^2 y)\le mt$. Since $mt$ is composite, the prime in this interval lies strictly below $mt$, which gives

$$
             mt/(1+\delta(t))<t_{k+1}<mt.
$$

In either direction the row grows by a factor greater than $3/2$ after it reaches $X$. For $s_k=t_k/m^k$ we therefore have

$$
 \left|\log s_{k+1}-\log s_k\right|\le\frac{c}{\log^2 t_k}.
$$

From any index $K$ with $t_K\ge X$, $\log t_{K+j}\ge\log t_K+j\log(3/2)$. The series of the displayed bounds converges by comparison with $\sum_{j\ge1}j^{-2}$. Hence $\log s_k$ has a finite real limit, and $s_k$ converges to a positive finite number. Upward rows approach it from below and downward rows from above.

This also ensures that the recursion defining the array supplies infinitely many rows. Each fixed row contains $O(\log x)$ entries up to $x$. A union of finitely many rows has the same bound, while $\pi(x)\sim x/\log x$. There is thus always a least prime missing from the preceding rows.

## Certifying the printed values

The checker computes the first four row seeds directly from the definition. A candidate prime's membership in an earlier row is decided by advancing that strictly increasing row until it reaches or passes the candidate. For the two arrays with $m=2$, take $K=52$; for the two with $m=3$, take $K=34$. In all sixteen cases the computed $t_K$ exceeds both $X$ and $(11/4)^{34}$. Thus $\log t_K>34$. Since $\log(3/2)>2/5$, the integral comparison gives

$$
 \left|\log(L/s_K)\right|<
 E=c\left(\frac1{34^2}+\int_0^\infty\frac{dv}{(34+2v/5)^2}\right)
   =c\left(\frac1{34^2}+\frac5{68}\right)<1.5\cdot10^{-10}.
$$

The rational enclosure for $L$ is $[s_K,s_K/(1-E)]$ in an upward row and $[(1-E)s_K,s_K]$ in a downward row. These follow from $e^E\le1/(1-E)$ and $e^{-E}\ge1-E$. In each case the enclosure lies strictly inside the corresponding decimal interval in the table. The verifier checks these comparisons with exact fractions and prints the seeds and $t_K$. Its primality tests use twelve prime bases within Sorenson and Webster's proven deterministic range. [Exact verifier](check_prime_array_limits.py) · [Jonathan Sorenson and Jonathan Webster, *Strong pseudoprimes to twelve prime bases*](https://arxiv.org/abs/1509.00864)

Shevelev's earlier sieve describes the downward doubling rows and their initial primes. In 2025 Pontus von Brömssen suggested using a stronger version of Bertrand's postulate for the row limits. The present argument supplies the summable error and the finite certificates. The first-column identifications discussed in the four records are separate assertions, and the source comments already correct the proposed identifications for the two doubling arrays. [Shevelev, Section 6](https://cs.uwaterloo.ca/journals/JIS/VOL15/Shevelev/shevelev19.pdf) · [A229607 comments](https://oeis.org/A229607) · [A229608 comments](https://oeis.org/A229608)
