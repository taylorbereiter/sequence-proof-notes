# Primes with two nonzero digits and many prime permutations

Exactly **33** decimal primes with two nonzero digits have at least as many distinct prime permutations as digits. They appear in the table below, in decimal. The largest is 7,000,000,001. Consequently, for every $n\ge11$, Murthy's A113598 requires at least three nonzero digits and
$$
  a(n)\ge 10^{n-1}+13.
$$
The bound is attained at $n=18$ in the OEIS table. Leading zeros in rearrangements count, as Richard J. Mathar observed in 2008. The general existence question already had a proof. [Original entry](https://oeis.org/A113598) · [Permutation-count sequence A039999](https://oeis.org/A039999)

| Nonzero digits | Qualifying primes |
|---|---|
| 1, 3 | 13, 31, 103, 3001 |
| 1, 7 | 17, 71, 107, 701, 7001, 10007, 70001, 700001, 100000007, 700000001, 1000000007, 7000000001 |
| 1, 9 | 1009, 9001, 10009, 90001, 900001 |
| 3, 7 | 37, 73, 307 |
| 7, 9 | 79, 97, 709, 907, 9007, 70009, 90007, 900007, 7000009 |

Every two-nonzero-digit prime must end in a digit coprime to 10. If the digits coincide or only one can end a prime, there are at most $n-1$ possibilities at width at most $n$. Digits 3 and 9 give multiples of three. For the remaining five pairs $(a,b)$ the possible prime values are
$$
   a10^j+b,\quad b10^j+a,\qquad 1\le j\le n-1.
$$
Both lists consist of distinct integers and are disjoint. The proof below certifies an upper bound for their combined prime count at every width. The companion program computes with integers and rational numbers and proves primality of the small surviving candidates by trial division. Run it with Python 3. [Complete certificate and checker](check_two_digit_primes.py)

**All large widths.** For each prime $p<2000$ coprime to $10ab$, inspect the powers of ten modulo $p$ until they return to 1. If the period is $h$ and $a10^r+b\equiv0\pmod p$, exclude the class $j\equiv r\pmod h$ for the first list and $j\equiv-r\pmod h$ for the second. At $j\ge4$ the divisor is proper. Sort these rows in order of increasing period, breaking ties by prime. Omit each class wholly contained in one already kept.

For either list and any collection of rows let $s(j)$ be the number of classes containing $j$. Its survival indicator is bounded above by the fourth Bonferroni polynomial $\sum_{k=0}^4(-1)^k\binom{s(j)}k$. This is 1 if $s(j)=0$ and equals $\binom{s(j)-1}4$ otherwise. Expand it over row subsets. Combining coincident intersections leaves signed integer weights $w_{v,m}$ on congruences $j\equiv v\pmod m$. The Chinese remainder theorem specifies every intersection exactly. On any interval of $N$ consecutive exponents the count in a class differs from $N/m$ by less than 1. Thus the survivor count is at most $DN+E$, where
$$
 D=\sum_{v,m} w_{v,m}/m,\qquad E=\sum_{v,m}|w_{v,m}|.
$$
Negating all residues preserves both quantities.

| Pair | Initial rows | Upper bound for $10^6 D$ | $E$ |
|---|---:|---:|---:|
| 1, 3 | 15 | 382923 | 173 |
| 1, 7 | 40 | 477787 | 15594 |
| 1, 9 | 25 | 477832 | 1824 |
| 3, 7 | 15 | 375468 | 391 |
| 7, 9 | 40 | 486043 | 15898 |

Consequently the combined count is at most $2D(n-1)+2E+6$, including the six possible prime exceptions at $j\le3$. Every row gives a value strictly less than $n$ for $n\ge2{,}000{,}000$.

**Remaining widths.** The checker applies all available congruences for exponents from 4 through 1,999,999, determines the first three exponents by trial division, and accumulates the surviving counts in both lists. Every width that can still qualify is at most 15. Trial division at these remaining exponents gives precisely the displayed primes whose original width qualifies. Finally, at width $n\ge11$, a prime with offset less than 13 from $10^{n-1}$ must have offset 1, 3, 7, 9 or 11. Offsets 1, 3, 7 and 9 have two nonzero digits, while offset 11 makes the result divisible by three.
