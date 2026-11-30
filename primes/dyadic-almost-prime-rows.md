# Exact row lengths in the dyadic almost-prime triangle

Andrew S. Plewe's A096352 groups the integers in $[2^m,2^{m+1})$ according to their number of prime factors, counted with multiplicity. For row $x\ge1$, let $B_x(r)$ count the integers in $[2^{x+r},2^{x+r+1})$ with exactly $r$ prime factors. The row consists of the distinct values of $B_x(1), B_x(2),\ldots$. Plewe suggested that its length is $2+\lfloor x(1+\sqrt5)/2\rfloor$. [A096352](https://oeis.org/A096352)

**Theorem.** The length of row $x$ is

$$
 L_x=\left\lfloor\frac{(x+1)\log 2}{\log(3/2)}\right\rfloor .
$$

The sequence $B_x(r)$ strictly increases from $r=1$ through $r=L_x$, and is constant thereafter. Row 8 is the first exception to the proposed Wythoff formula, with 15 entries instead of 14. The formulas eventually differ by an amount growing linearly in $x$, since $1/\log_2(3/2)>(1+\sqrt5)/2$.

**Proof.** Set $B_x(0)=0$, since $x\ge1$. Doubling is a bijection from the integers counted by $B_x(r-1)$ to the even integers counted by $B_x(r)$. Thus $B_x(r)-B_x(r-1)$ counts the odd members of the latter block. The least odd integer having exactly $r$ prime factors is $3^r$, so the difference vanishes whenever $3^r\ge2^{x+r+1}$.

Suppose now that $3^r<2^{x+r+1}$ and set

$$
 z=\frac{2^{x+r}}{3^{r-1}}>\frac32.
$$

There is an odd prime $q\in[z,2z)$. For $3/2<z<2$, take $q=3$. For $z\ge2$, Bertrand's postulate gives a prime strictly between $\lfloor z\rfloor$ and $2\lfloor z\rfloor$, and this prime lies in $[z,2z)$. Then $3^{r-1}q$ is odd, belongs to $[2^{x+r},2^{x+r+1})$, and has exactly $r$ prime factors even when $q=3$. The difference is strictly positive. [Ramanujan, *A proof of Bertrand's postulate*](https://ramanujan.sirinudi.org/Volumes/published/ram24.html)

Consequently the last strict increase is the largest positive $r$ with $(3/2)^r<2^{x+1}$, namely $L_x$. Equality of those powers is impossible by unique factorization. For $1\le x\le8$, exact integer comparison of $3^r$ and $2^{x+r+1}$ gives $3,5,6,8,10,11,13,15$; the proposed lengths are $3,5,6,8,10,11,13,14$. In particular $3^{15}<2^{24}$ and $3^{16}>2^{25}$. For the slope comparison, $3^5<2^8$ gives $\log_2(3/2)<3/5$, and $(1+\sqrt5)/2<5/3$.

The final row value belongs to A092097. Franklin T. Adams-Watters identified the stabilization index there in 2006. If the first displayed stabilization index is assigned index $j=1$, his formula is $j-1+\lfloor j/\log_2(3/2)\rfloor$; in the present notation $j=x+1$ and $m=x+L_x$. An earlier Lean submission for A092097 also gives the odd-part recurrence and a strict increase at the final step. Row length additionally requires showing that there are no repeated counts before stabilization. The odd witnesses above establish this at every level. [A092097](https://oeis.org/A092097) · [Earlier stabilization proof, PR 95117](https://github.com/lefttosolve2/open-math-agents/pull/95117)

The companion program reproduces all 56 published entries and then enumerates row 8 by unique factorization. Its fifteen entries are

$$
75,\ 285,\ 536,\ 736,\ 873,\ 959,\ 1013,\ 1044,\ 1062,\ 1072,\
1078,\ 1082,\ 1084,\ 1086,\ 1087 .
$$

[Exact enumeration](check_dyadic_almost_prime_rows.py)

## Growth of the limiting values

For the related cumulative sequence A052130, David W. Wilson identified $T(n)$ with the number of products of half-odd-primes $p/2$ whose value is at most $2^n$, including the empty product. In 2020 Robert G. Wilson v recorded a quadratic fit to $\log T(n)$ with negative leading coefficient. The asymptotic growth follows directly from an earlier theorem of Jean-Louis Nicolas. With $C_2=\prod_{p>2}(1-1/(p-1)^2)$, the twin-prime constant, it gives

$$
 T(n)\sim\frac{\log2}{4C_2}\,n\,2^n,\qquad
 \log T(n)=n\log2+\log n+\log\!\left(\frac{\log2}{4C_2}\right)+o(1).
$$

Indeed, each of the products has at most $n\log2/\log(3/2)<3n$ odd factors. Multiplying its odd numerator by enough factors of two to obtain exactly $3n$ factors gives a bijection onto all integers with $3n$ prime factors up to $2^{4n}$. Nicolas's uniform large-rank formula for the count up to $X$ with rank $k$ has main term $(4C_2)^{-1}(X/2^k)\log(X/2^k)$. Its range includes $X=2^{4n}$ and $k=3n$ for all sufficiently large $n$. Substitution proves the assertion. The limiting row value in A092097 equals $T(n+1)-T(n)$ for $n>0$, so it too is asymptotic to $(\log2)/(4C_2)\,n\,2^n$. This identifies the large-$n$ growth behind the observations using Nicolas's 1984 theorem. [A052130 and the original fit](https://oeis.org/A052130) · [Nicolas, *Sur la distribution des nombres entiers ayant une quantité fixée de facteurs premiers*](https://doi.org/10.4064/aa-44-3-191-200) · [Balazard's restatement, equation (7)](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf#page=11)
