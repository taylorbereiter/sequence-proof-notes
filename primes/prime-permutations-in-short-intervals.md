# Prime permutations near the beginning of a decimal decade

Let $a(n)$ denote A113598, Murthy's least $n$-digit prime with at least $n$ distinct prime permutations, and put $x=10^{n-1}$. For all sufficiently large $n$,
$$
 0<a(n)-x\le x^{0.525}.
$$
Moreover, in a window of length $O(x^{0.525})$ beginning at $x$, a single digit multiset contributes $\gg x^{0.525}/n^{11/2}$ primes, all in the window. These primes are all full-width permutations of each other, so the same upper bound on the order of the gap applies under the stricter convention that rearrangements must also have $n$ digits. [Murthy and Mathar's OEIS entry](https://oeis.org/A113598)

**Transfer of prime counts.** A set of $M$ distinct $n$-digit primes has at most $\binom{n+9}{9}$ digit multisets. At most $(K-1)\binom{n+9}{9}$ of those primes can lie in classes containing fewer than $K$ members of the set. In particular, all but $O(n^{10})$ qualify when $K=n$. Baker, Harman and Pintz's concluding bound gives, for all large $x$,
$$
 \pi(x+x^{0.525})-\pi(x)\ge 0.09 x^{0.525}/\log x .
$$
This exceeds the number of possible exceptions, giving the stated gap. The prime-counting theorem supplies the exponent. The digit argument applies to any interval in the decade. [Baker, Harman and Pintz, p. 562](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=31)

Runbo Li's 2025 preprint states a one-prime result at exponent $0.52$ and a quantitative prime-count result at $0.52+\varepsilon$. Using Theorem 1 as stated gives
$$
 a(n)-x=O\bigl(x^{0.52}(\log x)^{10}\bigr).
$$
Indeed take $1+(n-1)\binom{n+9}9$ consecutive disjoint intervals of length $3x^{0.52}$ after $x$. Their right endpoints $y$ are $(1+o(1))x$. Each interval contains the entire interval $[y-y^{0.52},y]$ to which Theorem 1 applies, with room at the left boundary. The primes thereby obtained exceed the exception count. The stronger local multiplicity estimate below also applies at any fixed exponent $0.52+\varepsilon<1$ by the preprint's Theorem 2 for small $\varepsilon>0$. [Li, Theorems 1 and 2, arXiv v8](https://arxiv.org/abs/2308.04458v8)

**Large classes inside one short window.** Choose $H=10^s$ as the least integral power of ten at least $x^{0.525}$. Since $H<10x^{0.525}$, for large $n$ the prime count $M$ in $[x,x+H)$ is $\gg H/n$. Write each suffix $p-x$ with $s$ digits, including left padding, then split it into blocks of lengths $s-t$ and $t=\lfloor s/2\rfloor$. Put $U=10^{s-t}$ and $V=10^t$, so that $H=UV$.

For a uniformly sampled prime in the window, each particular upper block has probability $O(1/U)$. Fixing the upper block restricts the prime to one interval of length $V$, which contains $O(V/\log V)$ primes by Brun–Titchmarsh. Each lower block has probability $O(1/V)$. A coprime residue modulo $V$ contributes $O(H/(\varphi(V)\log(H/V)))=O(U/n)$ primes, and other residues contain none since $x$ exceeds 5. Divide by $M$ and use $\log U,\log V\asymp n$. [Montgomery and Vaughan, Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

Under a uniform block of length $k$, the count of any given digit has mean $k/10$ and variance $9k/100$. The two marginal probability bounds and Chebyshev's inequality show that, except for a fraction $O(R^{-2})$ of the primes, each of the two component counts for each nonzero digit lies within $R\sqrt{s}$ of its uniform mean. The nine resulting suffix counts range over at most $O(R^9s^{9/2})$ histograms for $R\ge1$. A sufficiently large fixed $R$ leaves a positive proportion of the primes, proving that some single histogram contains $\gg H/n^{11/2}$ primes. The leading portion of their $n$-digit numbers is identical, so they differ only by permutations of the suffix.

More generally, if $\varepsilon_n>0$ tends to zero, all but $o(M)$ primes in this same window have at least $\varepsilon_n H/n^{11/2}$ prime permutations **inside the window**. Their exceptional proportion is $O(R^{-2}+\varepsilon_n R^9)$: discard the tails above, then sum the small classes among the retained histograms. Taking $R=\varepsilon_n^{-1/11}$ proves the claim.
