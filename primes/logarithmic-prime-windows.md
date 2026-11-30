# Every positive count occurs in a prime-anchored logarithmic interval

For every fixed real $\lambda>0$ and positive integer $m$, infinitely many primes $p$ satisfy

$$
 \#\{q\text{ prime}:p\le q\le p+\lambda\log p\}=m .
$$

In fact the number of such $p\le X$ is $X^{1-o(1)}$. For $\lambda=1$, this proves that every term of T. D. Noe's A120934 exists. Noe posed the upper-limit question in 2006 and noted that the prime tuples conjecture would suffice. The registry asks for an unconditional existence proof with the starting point prime. The statement follows from published prime-gap results. The quantitative assertion follows from Freiberg's construction. [OEIS A120934](https://oeis.org/A120934) · [Registry statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a120934.lean) · [Freiberg, *Short intervals with a given number of primes*, §3](https://arxiv.org/pdf/1508.00143#page=4)

## A short existence proof

Let $p_i$ be the $i$-th prime and let $C_i$ count the primes in $[p_i,p_i+\lambda\log p_i]$. Since $p+\lambda\log p$ increases with $p$, moving the starting point from $p_i$ to $p_{i+1}$ removes at most one old prime. Thus $C_{i+1}\ge C_i-1$.

Maynard's bounded-cluster theorem gives, for each fixed $m$, arbitrarily large $p_i$ with $p_{i+m-1}-p_i$ bounded in terms of $m$. Therefore $C_i\ge m$ arbitrarily far out. Westzynthius's large-gap theorem gives arbitrarily large $p_j$ with $p_{j+1}-p_j>\lambda\log p_j$; there $C_j=1$. After each index with $C_i\ge m$, take a later index with count one. The downward-step bound forces the value $m$ between them. The initial index may be taken arbitrarily large. [Maynard, *Small gaps between primes*, Theorem 1.1](https://annals.math.princeton.edu/2015/181-1/p07) · [Freiberg, introduction and reference 10 for Westzynthius's theorem](https://arxiv.org/pdf/1508.00143#page=1)

This proof also works with a window length $H(p)\to\infty$ if $p+H(p)$ is eventually nondecreasing and $H(p)=O(\log p)$.

## A quantitative consequence of Freiberg's proof

Freiberg's stated theorem concerns intervals with integer starting points. His construction also counts prime starting points. We give the deduction to make that distinction explicit. Fix $\lambda,m$ and let $x$ be the large parameter of §3 of his paper. Equations (3.9)–(3.12) give positive integers $g,h_1,\ldots,h_k$, an integer $h\ge0$, and $\gg_{\lambda,m} x/(\log x)^k$ integers $t\in[x,2x)$, with $k$ fixed. Write $b=gt+h$. For each selected $t$,

* all primes in $(b,b+(1+3\lambda)\log x]$ lie among $b+h_1,\ldots,b+h_k$, and at least $m$ of those candidates are prime;
* $h_k-h_1<\lambda\log x-1$ and $1<h_1\le h_k<2\lambda\log x$;
* $b=x^{1+o(1)}$, uniformly in the selected $t$, and $g>(1+3\lambda)\log x$ for sufficiently large $x$.

Select the $m$-th prime from the right among the candidates and call it $p$. All $m$ candidates that are prime and at least $p$ lie in the desired interval because their span is $<\lambda\log x\le\lambda\log p$. Its right endpoint stays inside Freiberg's interval since

$$
 p+\lambda\log p
 \le b+2\lambda\log x+\lambda(1+o(1))\log x
 < b+(1+3\lambda)\log x .
$$

The surrounding interval contains no other primes. Different $t$ give disjoint surrounding intervals and hence distinct $p$. Their number is $x^{1-o(1)}$, and all of them are at most $x^{1+o(1)}$. For any fixed $0<\delta<1$, choosing $x=X^{1-\delta}$ shows that the number through $X$ is at least $X^{1-\delta-o(1)}$ for all sufficiently large $X$. The trivial upper bound $X$ and the arbitrariness of $\delta$ prove the stated exponent. [Freiberg, §3, equations (3.9)–(3.15)](https://arxiv.org/pdf/1508.00143#page=5)

## A lower bound for the first occurrence

Let $a(m)$ be Noe's first prime in the case $\lambda=1$. One has

$$
 a(m)>m^{m/2}\quad(m\ge2),\qquad
 \log a(m)\ \ge\ \frac m2\bigl(\log m+\log\log m-\log 2+o(1)\bigr).
$$

Put $p=a(m)$, $y=\log p$. The primes following $p$ contribute $m-1$ to $\pi(p+y)-\pi(p)$. For $m\ge2$ the first prime $p$ is odd, so their spacing gives $y\ge2(m-1)$. The Montgomery–Vaughan Brun–Titchmarsh inequality at modulus 1 gives $m-1<2y/\log y$. Hence

$$
 2y>(m-1)\log y\ge(m-1)\log(2(m-1)).
$$

For $m\ge5$, the right-hand side exceeds $m\log m$: their difference is bounded below by $(m-1)\log 2-\log m-1>0$, using $\log(1-1/m)\ge-1/(m-1)$. For $m=2,3,4$, the respective first primes are $11,457,3251$. Finally $y>\tfrac12m\log m$ gives $\log y>\log m+\log\log m-\log 2$; substitution in $2y>(m-1)\log y$ yields the asymptotic version. The stronger $a(m)>m^m$ suggested by Charles Greathouse remains outside these estimates. [Montgomery and Vaughan, *The large sieve* (1973)](https://doi.org/10.1112/S0025579300004708) · [A120934, initial terms](https://oeis.org/A120934)
