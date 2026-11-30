# Disjoint blocks of prime residues summing to 100

In Dimitris Valianatos's A282100, take the least nonnegative residues modulo 100 of the successive primes. End each block as soon as its sum reaches 100, discard its overshoot, and start the next block at the next unused prime. The first block ends at 23 and has length nine. The next four primes, $29,31,37,41$, form the entire second block. Valianatos proposed a mean block length of $e$; Charles R. Greathouse IV proposed a rational value near 2.704, both in February 2017. [Original sequence and examples](https://oeis.org/A282100)

**Unconditional result.** Each of the following eleven lengths occurs in a positive lower proportion of the disjoint blocks:
$$
 2,\ 3,\ 4,\ 5,\ 6,\ 8,\ 10,\ 12,\ 15,\ 34,\ 100.
$$
For every fixed $\epsilon>0$, every sufficiently large interval $[X,X+X^{7/12+\epsilon}]$ contains the starting prime of a block of each of these lengths.

**Conditional result.** Suppose that each fixed finite word of reduced residues modulo 100 occurs among consecutive primes with its independent uniform frequency. Then every length from 2 through 100 has a positive limiting frequency among the disjoint blocks, and their mean tends to the rational number
$$
 2.704317095119765\ldots .
$$
This confirms Greathouse's proposed alternative under the leading term of the Lemke Oliver–Soundararajan prime-pattern conjecture. The unconditional mean remains open. [Lemke Oliver and Soundararajan, Main Conjecture](https://arxiv.org/abs/1603.03720)

## Disjoint blocks in constant residue runs

Let $U=\{1\le u<100:\gcd(u,100)=1\}$ and $k(u)=\lceil 100/u\rceil$. A full block in a constant run of $u$'s has length $k(u)$. If the run starts inside a partially filled block, at most $k(u)$ of its residues finish that block. Thus a run of $2k(u)$ residues contains a full block of length $k(u)$, whatever happened before the run. The set of all $k(u)$ is the set of eleven displayed integers.

Shiu's theorem on arbitrarily long strings of congruent primes already implies infinitely many such blocks. Maynard's Theorem 3.3 gives a positive lower proportion of primes beginning any fixed-length constant run in the prescribed reduced class. Assign each such run to the first full disjoint $k(u)$-block starting at or after its first prime and wholly within the run. The assigned block starts within $k(u)$ primes of the run's start, so its multiplicity in this assignment is at most $k(u)+1$. This proves a positive lower density among prime indices. Since there are at most $N$ disjoint blocks among the first $N$ primes, the same conclusion holds relative to the number of blocks. [Shiu (2000)](https://doi.org/10.1112/S0024610799007863) · [Maynard, Theorem 3.3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0010437X16007296)

For the short-interval assertion, fix $u\in U$ and $m=2k(u)$. We show that every sufficiently large interval of the stated length contains $m$ consecutive primes all congruent to $u\bmod100$. It is enough to take $0<\epsilon<5/12$. Let $K$ be supplied by Maynard's Theorem 3.4 for $m$ and $\epsilon/2$. Set $D=100\prod_{p\le K}p$, and take the $K$ offsets $h_j=jD$, $1\le j\le K$.

Restrict a translation $s$ by $s\equiv u\bmod100$ and $s\equiv1\bmod p$ for every $p\le K$ outside $\{2,5\}$. For each integer $h\in[h_1,h_K]$ outside the selected offsets, choose a different auxiliary prime $\ell_h>\max(100,K,h_K)$ and require $s\equiv-h\bmod\ell_h$. These congruences are compatible. Write the resulting progression as $s=a+Mt$, with $0\le a<M$. Its $K$ forms $a+Mt+h_j$ are admissible. At primes dividing $M$ every form is nonzero by construction. At other primes $p>K$ at most $K$ residues of $t$ are forbidden. All $p\le K$ divide $M$. Moreover every integer $s+h$ at an unselected offset is composite for sufficiently large $s$.

Select $t$ in an interval beginning at $x\asymp X/M$ of length $y\asymp X^{7/12+\epsilon}/M$, leaving room to keep the whole translated segment inside the original interval. The constants $M,h_K$ are fixed. Thus $x^{7/12+\epsilon/2}\le y\le x$ eventually; all coefficient bounds of Theorem 3.4 also hold eventually. The theorem supplies at least $m$ prime values in one translated tuple. Every intervening prime belongs to the tuple, so they are consecutive and all have residue $u$. There are finitely many required classes, which proves the assertion simultaneously for all eleven lengths. [Maynard, Theorem 3.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0010437X16007296)

## Passing from prime patterns to the actual block frequencies

Write $P(z)=\sum_{u\in U}z^u$, and let $[z^{<100}]F(z)=\sum_{s=0}^{99}[z^s]F(z)$. In an independent stream of uniform residues from $U$, the length $T$ of a block starting with sum zero has
$$
 t_j=\Pr(T>j)=[z^{<100}](P(z)/40)^j,\qquad
 \Pr(T=k)=t_{k-1}-t_k .
$$
Here $t_0=1$, $t_{100}=0$. For every $2\le k\le100$ there is positive probability of seeing $k-1$ copies of 1 followed by 99, which gives exactly length $k$.

The prime-pattern assumption samples all starting positions, whereas the sequence samples only block boundaries. To justify the passage, consider the running sum $s\in\{0,\ldots,99\}$, reset to zero whenever the next addition reaches 100. The word $99,1,1,99$ takes every state to zero: the successive sets of possible states are $\{0,99\}$, $\{0,1\}$, $\{1,2\}$, and $\{0\}$.

In a two-sided independent uniform stream, there is almost surely a reset word somewhere before each position. Hence the state at that position is a stationary function of the past. Denote by $b$ the probability that a position starts a block. That event depends only on earlier residues, so the probability of starting a block of length $k$ there is $b\Pr(T=k)$. Each position belongs to exactly one block. Counting the $k$ ways in which a length-$k$ block can cover a given position yields $1=b\sum_k k\Pr(T=k)$.

For the prime stream the same frequencies follow from the assumed equidistribution of each finite word. Look back $4L$ places from a position and inspect the $L$ disjoint four-letter groups there. Under the assumption, the limiting fraction containing no reset word in those groups is $(1-40^{-4})^L$. At all other positions the true state can be reconstructed from that lookback alone. The next 100 residues suffice to determine the length if the position starts a block. These finite-window events have exactly their independent-model limiting frequencies. Let $L\to\infty$; the uncertain fraction tends to zero. The initial primes through 5 and the finite starting boundary do not affect any frequency. Thus the proportion of length-$k$ blocks among block starts tends to $\Pr(T=k)$, and boundedness of the lengths gives convergence of their mean.

The mean is rational because the following computation is in the finite ring of rational polynomials modulo $z^{100}$:
$$
 \mathbb E T=\sum_{j=0}^{99}t_j=[z^{<100}]\frac{1}{1-P(z)/40}.
$$
An independent computation takes $E(0)=0$ and $E(t)=1+\tfrac1{40}\sum_{u\in U,u<t}E(t-u)$ for $1\le t\le100$. Both give the same exact fraction at $t=100$, lying strictly between 2.70431709511976 and 2.70431709511977. The verifier reproduces the first 40 source blocks, checks the reset word for every possible entering state and checks all the predicted probabilities. [Exact verifier](check_prime_residue_stopping.py)

The public registry search for A282100 on 30 November 2026 returned one open submission. It states Valianatos's conjecture for successive disjoint blocks and records Greathouse's alternative. [Registration, PR 120912](https://github.com/lefttosolve2/open-math-agents/pull/120912)
