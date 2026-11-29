# The integer part of the ratio of two consecutive factorial prime counts

Let $a(n)=\pi((n+1)!)-\pi(n!)$, where $\pi(x)$ counts primes at most $x$. In 2006 Mohammed Bouayoun recorded two claims about this sequence. His proposed inequality $n+1/2\le a(n)/a(n-1)\le n+2/3$ fails at $n=3$, since $a(3)/a(2)=6/2=3$. The floor identity in the same comment holds for every $n\ge3$. [OEIS A061232](https://oeis.org/A061232)

**Theorem.** For every integer $n\ge4$,
$$
 (n-1)a(n-1)<a(n)<n\,a(n-1).
$$
Consequently $\lfloor a(m+1)/a(m)\rfloor=m$ for every integer $m\ge3$.

## The analytic estimate

Write $t=n!$, $L=\log t$, $u=\log(n+1)$, $v=\log n$, and $f(s)=1/s+1/s^2$. For $x>2\,953\,652\,287$, Dusart's Theorem 6.9, equation (6.7), gives
$$
 f(\log x)\le\frac{\pi(x)}x\le f(\log x)+\frac{3}{(\log x)^3}.
$$
The coefficient 3 rounds up his 2.334. For $n\ge22$, all three factorial arguments below exceed the threshold. [P. Dusart, *Estimates of some functions over primes without R.H.*, p. 9](https://arxiv.org/pdf/1002.0442#page=9)

Set $D_k=a(n)-k\,a(n-1)=\pi((n+1)t)-(k+1)\pi(t)+k\pi(t/n)$. In the rest of this section assume $n\ge22$. Integration gives $L\ge\int_1^n\log x\,dx\ge n(v-1)$, so $v>3$ gives $L\ge2n$. Also $v\le u\le n/6$. The last bound holds at $n=22$ and $x/6-\log(x+1)$ increases thereafter. In particular,
$$
 L-v\ge 4L/5,\qquad L+u\le6L/5,\qquad
 \frac{(n+1)u}{L}\le \frac{21}{20}\frac{61}{60}\frac32<\frac53.
$$
For the last inequality, use $u\le v+1/n\le(61/60)v$, $n+1\le21n/20$, and $v/(v-1)\le3/2$.

**Lower bound.** The derivative of $f$ gives $f(L+u)\ge f(L)-u(L^{-2}+2L^{-3})$. Use this at $(n+1)t$, the upper prime-count bound at $t$, and $f(L-v)\ge1/L$ at $t/n$. Then
$$
 \frac{LD_{n-1}}t
 \ge 2-\frac1n+\frac1L
       -\frac{(n+1)u}{L}\left(1+\frac2L\right)-\frac{3n}{L^2}
 >2-\frac1{20}-\frac53\frac{21}{20}-\frac3{80}>0 .
$$

**Upper bound.** Since $f(L+u)-f(L)\le-u/[L(L+u)]$, the prime-count bounds at the same three arguments give
$$
 \frac{LD_n}{t}
 \le-\frac{(n+1)u}{L+u}
 +\frac{L}{L-v}+\frac{L}{(L-v)^2}+\frac{3L}{(L-v)^3}
 +\frac{3(n+1)}{L^2}.
$$
The arithmetic-geometric mean inequality for $1,\ldots,n$ gives $L\le n\log((n+1)/2)$, hence $nu-L\ge n\log 2$. Splitting $L/(L-v)=1+v/(L-v)$ and multiplying the displayed upper bound by $L$ now gives
$$
 \frac{L^2D_n}{t}
 \le -\frac56 n\log2+\frac54v+\frac{25}{16}
       +\frac{375}{64L}+\frac{3(n+1)}{L}
 <4-\frac{25n}{72}<0 .
$$
Here $\log2>2/3$, $v\le n/6$, $L\ge40$, and $(n+1)/L\le21/40$. The two strict inequalities prove the theorem for $n\ge22$.

## The remaining integers

For $4\le n\le9$, sieving through $10!$ gives
$$
 (a(3),\ldots,a(9))=(6,21,98,547,3556,26738,227720).
$$
Each adjacent pair satisfies the asserted inequalities. For $10\le n\le21$, apply Dusart's Theorem 6.9, equation (6.6), at the same three factorials. They all exceed $60\,184$, so
$$
 \frac{x}{\log x-1}\le\pi(x)\le\frac{x}{\log x-1.1}.
$$
The accompanying checker evaluates these bounds with rational arithmetic, substitutes them into $D_{n-1}$ and $D_n$, and verifies the required strict signs for each of the twelve indices. For each logarithm it writes $x=2^k y$, $1\le y<2$, and applies the series for $\log y=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ with $z=(y-1)/(y+1)$, also using the series at $y=2$. After eight terms, the omitted sum is between zero and $2z^{17}/[17(1-z^2)]$. The same finite ratios can be checked directly against the published sequence values. This is a mathematical proof with an exact Python check for the finite range. [Reproducible checker](check_factorial_prime_ratios.py) · [Dusart, p. 9](https://arxiv.org/pdf/1002.0442#page=9) · [OEIS values](https://oeis.org/A061232)

Earlier Lean work refuted the printed bounds and also refuted a proposed reindexing of their upper bound. This theorem addresses the floor identity in Bouayoun's comment. [Statement and accompanying prior arguments](https://github.com/lefttosolve2/open-math-agents/pull/11135) · [Accepted disproof](https://github.com/lefttosolve2/open-math-agents/pull/15692)

## The size of the difference

The same unconditional prime estimates give

$$
\frac{a(n)}{a(n-1)}
=n-\frac{n}{\log(n!)}+O\!\left(\frac1n\right)
=n-\frac{1}{\log n-1}+O\!\left(\frac1n\right).
$$

To see this, put $x=n!$, $L=\log x$, $u=\log n$, $v=\log(n+1)$ and $f(s)=1/s+1/s^2$. Dusart gives $\pi(y)=y f(\log y)+O(y/\log^3 y)$. For $w=-u,0,v$,

$$
L^2 f(L+w)=L+1-w+O\!\left(\frac{w^2+|w|}{L}\right).
$$

This follows by dividing $L^2$ by $L+w$ and then expanding $L^2/(L+w)^2$. Set $D=na(n-1)-a(n)=(n+1)\pi(x)-n\pi(x/n)-\pi((n+1)x)$. Substitution gives

$$
\frac{L^2D}{x}
=(n+1)v-u-L-1+O\!\left(\frac{n(1+v^2)}{L}\right)
=n+O(\log n).
$$

Indeed $L=n\log n-n+O(\log n)$ by integral comparison, and $(n+1)v-u=n\log n+O(1)$. Also $a(n-1)=\pi(x)-\pi(x/n)=(x/L)(1+O(1/L+1/n))$. Dividing yields $D/a(n-1)=n/L+O(1/n)$. Substituting the same estimate for $L$ proves the second displayed asymptotic. In particular the ratio approaches $n$ from below, with its distance to $n$ asymptotic to $1/\log n$.
