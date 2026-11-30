# A short proof of Noe's Section I prime density

Tony D. Noe asked in 2007 whether Section I primes have relative density zero. A prime $p$ in the dyadic interval $2^n<p<2^{n+1}$ belongs to Section I if $\varphi^n(p)=2$. Let $a(n)$ count these primes. The catalog asks for the ratio in each dyadic interval to tend to zero. [A135832](https://oeis.org/A135832) · [A135833](https://oeis.org/A135833) · [catalog statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a135833.lean)

This exact conjecture already has an earlier public Lean proof by **@asieke**, giving the explicit upper bound $6\cdot 2^{1024}(n+1)(50/51)^n$ on the dyadic ratio for $n\ge16$. The following two classical routes give independent short proofs. [Earlier proof, immutable revision](https://github.com/asieke/open-math-agents/blob/7e6998cdafaa4faef8054225ab596a1260f5e647/proofs/oeis-a135833.lean) · [PR #122251](https://github.com/lefttosolve2/open-math-agents/pull/122251)

**Closure.** Adjoin 2 to the Section I primes to form $\mathcal P$. Noe's Theorem 3 states that every prime factor of $p-1$, for $p\in\mathcal P$, belongs to $\mathcal P$. The first missing prime is 19. Its chain to 2 is $19,18,6,2$, of length three, while $16<19<32$. Noe's erratum concerns Theorems 4 and 5. [Noe, Theorem 3](https://cs.uwaterloo.ca/journals/JIS/VOL11/Noe/noe080107.pdf#page=5) · [erratum](https://cs.uwaterloo.ca/journals/JIS/VOL11/Noe/noe-remark.pdf)

**A direct density proof.** For each prime $q\equiv1\bmod19$, closure excludes $q$ from $\mathcal P$, and therefore excludes every $p\equiv1\bmod q$ from $\mathcal P$. Given any finite set $S$ of these primes $q$, the Chinese remainder theorem and the prime number theorem in the fixed progressions modulo $\prod_{q\in S}q$ bound the upper relative density of $\mathcal P$ by
$$
 \prod_{q\in S}\left(1-\frac1{q-1}\right).
$$
The same bound holds among the primes in $(x,2x]$ as $x\to\infty$, by subtracting the progression estimates at the endpoints. The reciprocals of the primes $q\equiv1\bmod19$ have divergent sum. Let $S$ increase to conclude that the dyadic relative density is zero.

**A power saving.** Kevin Ford's Theorem 1 states that a predecessor-closed set of primes omitting a prime has counting function $O(x^{1-c})$, with $c>0$ depending only on the first missing prime. Applied to $\mathcal P$, this gives $a(n)=O(2^{(1-c)n})$. The dyadic ratio is $O(n2^{-cn})$ by the prime number theorem. [Ford, Theorem 1](https://arxiv.org/abs/1212.3498)

## Numbers at bounded distance from maximal height

Let $W$ be completely additive, with $W(2)=1$ and $W(p)=W(p-1)$ for every odd prime $p$. Shapiro's height formula identifies $W(m)$ for odd $m>1$ with the number of iterations of $\varphi$ to reach 2. For even $m$ the iteration count is $W(m)-1$. These identities also follow by verifying $W(\varphi(m))=W(m)-\mathbf1_{2\mid m}$ from the prime factorization. [Shapiro's height formula in Bal and Bhatnagar, Theorem 1](https://math.colgate.edu/~integers/u11/u11.pdf)

The deficit $D(m)=\log_2 m-W(m)$ is completely additive. It is nonnegative, by induction: $D(2)=0$ and $D(p)=D(p-1)+\log_2(p/(p-1))>D(p-1)$ for odd primes. For any fixed $B>0$, the set $\mathcal P_B=\{p:D(p)<B\}$ is predecessor-closed. A prime outside it exists. Choose $k$ so $k\log_2(3/2)\ge B$, then choose a prime $q\equiv1\bmod{3^k}$ by Dirichlet's theorem. Now $D(q)> D(q-1)\ge kD(3)\ge B$. Ford gives $\#\{p\le x:p\in\mathcal P_B\}=O_B(x^{1-c_B})$ for some $0<c_B<1$.

Every integer of deficit below $B$ has all prime factors in $\mathcal P_B$. For any fixed $1-c_B<\sigma<1$, partial summation gives $\sum_{p\in\mathcal P_B}p^{-\sigma}<\infty$. Hence
$$
 \#\{m\le x:D(m)<B\}
 \le x^\sigma \prod_{p\in\mathcal P_B}(1-p^{-\sigma})^{-1}
 =O_{B,\sigma}(x^\sigma).
$$
Taking $B=1$ includes the original Section I primes. This consequence applies Ford to a family of closed sets. The stronger quantitative weights in the earlier Lean proof also bound every fixed deficit after changing the multiplicative constant.

The accompanying integer sieve computes actual totient chains through 524,287, reproduces the first 18 dyadic counts, and checks both additivity and the predecessor closure at every applicable argument in that range. [Verifier](check_section_i.py)
