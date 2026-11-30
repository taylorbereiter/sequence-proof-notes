# The distribution of the least deficient multiplier

For $n\ge2$, let $a(n)$ be the least positive deficient integer $k$ for which $kn$ is perfect or abundant. Michel Marcus's two conjectures on this sequence concern its possible values and the first appearances of powers of two. Hao Li proved that the first conjecture is equivalent to the classical almost-perfect-number conjecture. We determine which values have positive natural density, and how often $a(n)$ exceeds a large threshold. Both conclusions hold irrespective of whether any further almost perfect numbers exist. [OEIS A215926](https://oeis.org/A215926) · [Hao Li's prior structural results](https://github.com/Leo309/lean-open-problems/tree/main/a215926)

Let $h(n)=\sigma(n)/n$, where $\sigma$ sums the positive divisors. A number $k$ is deficient when $h(k)<2$ and almost perfect when $\sigma(k)=2k-1$; in particular, 1 is almost perfect. Write $d(S)=\lim_{x\to\infty}x^{-1}\#\{n\le x:n\in S\}$ when this limit exists.

**Theorem.** For each integer $k\ge1$, the set $\{n\ge2:a(n)=k\}$ has a natural density. It is positive exactly when $k=3$ or $k$ is almost perfect. All other fibers are empty. For real $y\to\infty$,

$$
d\{n\ge2:a(n)>y\}\sim \frac{e^{-\gamma}}{\log y},
$$

where $\gamma$ is Euler's constant. The input-density limit is taken first for each fixed $y$.

## Existence and support of the densities

The prime-power factorization of $h$ gives $h(uv)\le h(u)h(v)$, with equality for coprime arguments. Indeed, at a shared prime the product of the two geometric sums contains each term in the single geometric sum. The same factorization shows that $h$ increases weakly under passage to a multiple.

Even $n$ have $a(n)\le3$ because $3n$ is a multiple of the perfect number 6. For odd $n>1$, the powers $2^m$ eventually work because $h(2^m)=2-2^{-m}$ and $h(n)>1$. If a deficient $k$ between $K=2^m$ and $2K$ has $2k-\sigma(k)\ge2$, then $h(k)\le2-2/k<2-1/K=h(K)$. Hence if $k$ works for an odd $n$, the smaller power $K$ already works. Every value at odd $n$ is therefore almost perfect. This part is also contained in Li's structural theorem.

We use a result of Jennings, Pollack and Thompson. For any fixed product $P$ of distinct primes, among integers $r$ coprime to $P$ the quantity $1/h(r)$ has a continuous, strictly increasing limiting distribution on $[0,1]$. Apply their Theorem 1.4 to the multiplicative function $f(r)=\mathbf{1}_{(r,P)=1}$. Its prime values are 1 except at a finite set, so its prime mean parameter is 1. The higher-prime-power summability assumption follows by geometric summation. The remaining bound for the prime-power sum follows from $f\le1$ and $\pi(x)+O(\sqrt{x}\log x)\ll x/\log x$. The normalizing mean is $\varphi(P)/P>0$. Thus each open subinterval of $(1,\infty)$ for $h(r)$ occurs with positive natural density among all integers subject to this coprimality condition. [Jennings, Pollack and Thompson](https://arxiv.org/abs/1306.0537)

Fix $k$, and let $P$ be the product of the primes at most $k$, taking $P=1$ if $k=1$. Write $n=br$ uniquely so that $b$ contains the entire prime-power part of $n$ supported on $P$, and $(r,P)=1$. For every $1\le j\le k$ one has $h(jn)=h(jb)h(r)$. If $k$ is deficient, the condition $a(br)=k$ is therefore

$$
  \frac{2}{h(kb)}\le h(r)<
  \min_{j<k,\;h(j)<2}\frac{2}{h(jb)},
$$

with the minimum of the empty set interpreted as infinity. Each fixed $b$ contributes a density, including when the interval is empty. The union over $b$ has a density as well: the upper density discarded by restricting to $b\le H$ is at most $\sum_{b>H}1/b$, where the sum is over positive integers supported on $P$. It tends to zero since the full sum is $\prod_{p\mid P}(1-1/p)^{-1}$. A nondeficient $k$ has an empty fiber by definition.

If $k>1$ is almost perfect, each smaller deficient $j$ satisfies $h(j)\le2-1/j<2-1/k=h(k)$. The interval above with $b=1$ has nonempty interior strictly above 1. Its coprime inputs have positive density. All multiples of 6 give $a(n)=1$. To realize 3 with positive density, take $n=2r$, $(r,6)=1$ and $1<h(r)<8/7$. The multipliers 1 and 2 fail, while 3 succeeds since $6\mid 3n$. This proves the support assertion, including for every hypothetical almost perfect number.

## Exact threshold at powers of two

For $K=2^m\ge4$ and all $n\ge2$,

$$
 a(n)>K\quad\Longleftrightarrow\quad h(n)<1+\frac{1}{2K-1}.
$$

Every deficient $j\le K$ has $h(j)\le2-1/j\le h(K)$, so the strict inequality on the right excludes every such multiplier by submultiplicativity. In the other direction, even $n$ have $a(n)\le3$. For odd $n$ the power $K$ is coprime to $n$ and succeeds whenever $h(n)\ge2/h(K)$. These facts also handle equality at the threshold.

Lean 4.33.1 checked this exact dyadic equivalence against the original formal-conjectures definition of $a$. The proof imports helper results from Hao Li. Its axiom report contains the three standard Lean axioms. The density and asymptotic results are proved in prose. [Lean theorem](../lean/DyadicThreshold.lean) · [Verification and prior source](../lean/dyadic-verification.md)

## Asymptotic tail

Erdős had already proved the following small-abundancy asymptotic for $\sigma(n)/n$. We give the short argument to show how it applies to the multiplier threshold. [Erdős’s 1946 Theorem 3](https://users.renyi.hu/~p_erdos/1946-11.pdf#page=3) · [Later account, equation (3)](https://www.renyi.hu/~p_erdos/1974-19.pdf#page=2)

For $T\to\infty$ let $F(T)=d\{n:h(n)<1+1/T\}$. An integer in this set has no prime factor at most $T$. The natural density of integers with no prime factor at most $z$ is $M(z)=\prod_{p\le z}(1-1/p)$, so $F(T)\le M(T)$.

For a lower bound take $z=T\log T$. Among integers with no prime factor at most $z$, the conditional mean of $h(n)-1$ is

$$
 \prod_{p>z}(1-p^{-2})^{-1}-1=O(1/z).
$$

Indeed $h(n)=\sum_{d\mid n}1/d$. For fixed $z$, each $d$ having no prime factor at most $z$ divides a fraction $1/d$ of the restricted integers, by coprimality. Termwise averaging is justified by the unconditional average contribution of $d>D$, bounded by $\sum_{d>D}d^{-2}$, with division by the fixed positive density $M(z)$. The Euler product estimate follows from $\sum_{p>z}p^{-2}\le\sum_{m>z}m^{-2}=O(1/z)$. Markov's inequality bounds the conditional upper density with $h(n)-1\ge1/T$ by $O(T/z)$. Consequently

$$
 M(T\log T)\big(1-O(1/\log T)\big)\le F(T)\le M(T).
$$

Mertens's product theorem gives $M(z)\sim e^{-\gamma}/\log z$. It follows that $F(T)\sim e^{-\gamma}/\log T$. At the dyadic threshold put $T=2K-1$. For $K\le y<2K$, the tails at $K$ and $2K$ bound the one at $y$, and all three logarithms are asymptotically equivalent. This proves the stated asymptotic. [Mertens's product theorem](https://math.colgate.edu/~integers/graham17/graham17.pdf)

The support and density conclusions concern Marcus's sequence even if exotic almost perfect numbers exist. Their existence, and hence Marcus's first conjecture, remains open. [Finite verification of the exact dyadic criterion](check_deficient_multiplier.py)
