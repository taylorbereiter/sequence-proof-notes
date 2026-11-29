# Unconditional order of growth for Sun's square-root representation counts

For an integer $n$, let $A_-(n)$ count the primes $p\le(n+1)/2$ for which $\lfloor\sqrt{n-p}\rfloor$ is prime. Let $A_+(n)$ count the primes $p<n$ for which $\lfloor\sqrt{n+p}\rfloor$ is prime. Let $B(n)$ count the primes $p\le n$ for which $\lfloor\sqrt{n-p}\rfloor$ is a perfect square. Then
$$
 A_-(n)\asymp\frac{n}{(\log n)^2},\qquad A_+(n)\asymp\frac{n}{(\log n)^2},
 \qquad B(n)\asymp\frac{n^{3/4}}{\log n}.
$$
Here $f\asymp g$ means $c g(n)\le f(n)\le C g(n)$ for some fixed positive $c,C$ and all sufficiently large integers $n$. The proof is unconditional. It provides no explicit cutoff or limiting constants.

## Lower bounds

Järviniemi's Theorem 3.2 gives constants $K,d>0$ so that, in any family of pairwise disjoint intervals $[y,y+\sqrt y]$ with integer $y\in[X,2X]$, at most $K X^{0.08}$ of the intervals satisfy
$$
 \pi(y+\sqrt y)-\pi(y)\le d\,\frac{\sqrt y}{\log X}.
$$
Take $c=1/2$ and $\nu=0.01$ in the theorem. [Järviniemi, Theorem 3.2, 2022 preprint](https://arxiv.org/html/2212.10965v2)

Fix a large $n$. For a minus sign, choose all eligible integer roots $q$ with
$$
 2n/3\le q^2\le3n/4.
$$
For the plus sign choose $5n/4\le q^2\le4n/3$. In either case $D=|n-q^2|\in[n/4,n/3]$. In the minus case the integer witnesses $p$ for this value of $q$ are precisely those in $[D-2q,D]$. In the plus case they are precisely those in $[D,D+2q]$. This follows from the inequalities $q^2\le n\pm p<(q+1)^2$. All prime witnesses in the chosen intervals are positive and below $n/2$ for sufficiently large $n$.

Write $y$ for the left endpoint of the appropriate interval. With $X=n/5$, all selected $y$ lie in $[X,2X]$ for large $n$. Also $\sqrt y<2q$. For a fixed sign, different $q$'s yield pairwise disjoint closed intervals of allowable $p$, since the endpoints are integers and each integer $p$ has a unique root. Therefore their subintervals $[y,y+\sqrt y]$ are disjoint. All except at most $K X^{0.08}$ selected roots contribute at least $d\sqrt{X}/\log X$ different prime witnesses each.

For $A_\pm$, the prime number theorem gives at least a fixed positive multiple of $\sqrt n/\log n$ prime roots $q$, since the endpoints of each chosen range for $q$ are distinct fixed multiples of $\sqrt n$. For $B$, taking $q=m^2$ gives at least a fixed positive multiple of $n^{1/4}$ different square roots $q$, by counting integers $m$ between $(2n/3)^{1/4}$ and $(3n/4)^{1/4}$. In both cases discarding $O(n^{0.08})$ roots leaves at least half for large $n$. Multiplication by the witness count gives the lower bounds.

## Upper bounds

The Brun–Titchmarsh inequality with modulus 1 bounds the number of primes in any interval of length $H\ge3$ in the nonnegative reals by $O(H/\log H)$, uniformly in the starting point. We may count a closed interval by extending its length by 1. [Montgomery and Vaughan, *The large sieve*, 1973](https://doi.org/10.1112/S0025579300004708)

In each of the prime-root problems, all possible $q$ are bounded by $\sqrt{2n}$, so there are $O(\sqrt n/\log n)$ possible prime roots by the prime number theorem. The eligible interval for each root has length $O(\sqrt n)$. Enlarging it to length $4\sqrt n$ if needed and applying Brun–Titchmarsh gives $O(\sqrt n/\log n)$ primes per root. This proves both upper bounds for $A_\pm$. For $B$, there are $O(n^{1/4})$ possible $q=m^2$ and the same uniform bound per root applies. This gives $B(n)=O(n^{3/4}/\log n)$.

**Relation to prior work.** These estimates apply Järviniemi's short-interval theorem and the classical Brun–Titchmarsh upper bound to the representation counts associated with Sun's A237720 and A237721. The proof establishes upper and lower bounds by constant factors. The all-input proofs in the companion notes address the exact finite exceptions. This growth argument is presented in prose and uses no numerical calculation. [A237720](https://oeis.org/A237720) · [A237721](https://oeis.org/A237721)
