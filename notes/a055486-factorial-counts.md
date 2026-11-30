# Four further multiplicities of the divisor sum at factorials

Let $a(n)$ count the positive integers $x$ for which $\sigma(x)=n!$, where $\sigma$ is the sum of all positive divisors. The published A055486 table ends at $a(28)=2\,626\,331\,088\,771\,946$. Two independent coefficient calculations give the next values. [OEIS A055486](https://oeis.org/A055486) · [Reference table](https://oeis.org/A055486/b055486.txt)

| $n$ | $\#\{x\ge1:\sigma(x)=n!\}$ |
|---:|---:|
| 29 | 17,863,070,086,185,424 |
| 30 | 98,766,580,449,736,226 |
| 31 | 891,803,098,690,902,849 |
| 32 | 5,859,696,847,930,911,816 |

Max Alekseyev supplied A055486 terms 16–28 in 2012 and published the general method of multiplying truncated Dirichlet series for inverse multiplicative-function calculations in 2016. The enumeration here uses his method. The single-prime check below uses a second counting order. Jaroslav Krizek’s A354074 asks whether 2 is the sole factorial outside the image of $\sigma$. Carl Pomerance had also stated this expectation in discussing common values of $\varphi$ and $\sigma$. The finite results address these factorials. [Alekseyev, sections 5–6](https://cs.uwaterloo.ca/journals/JIS/VOL19/Alekseyev/alek5.pdf) · [A354074](https://oeis.org/A354074) · [Pomerance’s slides](https://math.dartmouth.edu/~carlp/erdostalkwcnt.pdf)

## Counting every solution

Set $N=30!$. For every prime $q$ form a choice list $D_q=\{\sigma(q^a):a\ge1,\ \sigma(q^a)\mid N\}$. Each positive integer has a unique prime factorization, and $\sigma$ is multiplicative on coprime arguments, so each solution at a divisor $t$ of $N$ corresponds to a unique way of obtaining $t$ by choosing at most one element from each $D_q$. Geometric sums increase strictly with $a$, so no choice within a prime group is duplicated.

The verifier constructs the lists as follows. For $a=1$, a divisor $d$ of $N$ supplies the candidate $q=d-1$. For $a=2,3,4$, the inequalities $q^a<\sigma(q^a)<(q+1)^a$ determine $q$ as $\lfloor d^{1/a}\rfloor$. For odd $q$, the parity of $d$ agrees with that of $a+1$. For $a\ge5$, sieve all primes $q\le N^{1/5}$ and test the powers directly. Check $q=2$ separately in the small exponents. Every candidate prime passes FLINT’s proven-primality operation `fmpz.is_prime()`. The enumeration for $30!$ finds 302,205 prime groups containing 302,222 choices. [FLINT primality documentation](https://flintlib.org/doc/fmpz.html)

Represent a divisor by its vector of prime exponents. Starting with one way to obtain 1, process each group by adding the preceding count at $t/d$ for every $d\in D_q$ dividing $t$. Keep the unchanged count for omitting $q$. After all groups, the resulting coefficient at $t=n!$ is $a(n)$. The full grid has 2,332,800 cells. Every unsigned 64-bit addition is tested for overflow, and all additions pass.

For a second count observe that 29 divides $29!$ and $30!$ exactly once. A solution therefore chooses precisely one prime power $q^a$ for which $29\mid\sigma(q^a)$. First construct the grid on divisors of $N/29$ using only choices whose divisor sums are coprime to 29. For each marked choice $d=\sigma(q^a)$, count completions with product $t/d$ after excluding the other choices of that same prime $q$. If $F(u)$ denotes the grid count and $E(u)$ the count omitting $q$, then $E(u)=F(u)-\sum_{e\in D_q,\,e\mid u}E(u/e)$ for $29\nmid u$. Every such $e$ exceeds one, so this recursion terminates. Sum the completions over the possible marked choices. This smaller grid also yields all the reference terms 1–28 directly.

The full and single-prime counts reproduce all 28 published terms. A separate prime-power enumeration for $30!$ using the parity of the exponent and divisibility of $\sigma(q)$ in odd powers matched the FLINT-generated list exactly, including the prime bases and exponents. For $32!$ there are 670,409 prime groups containing 670,432 choices. Both 29 and 31 occur exactly once in $31!$ and $32!$. Distinguished-prime grids computed separately using these two primes give the same count for every factorial through $32!$. The completion totals are summed as unbounded Python integers.

## Reproduction

`verify_factorial_counts.py` constructs the prime powers and verifies both counting procedures from scratch. The runs used NumPy 2.4.4 and python-flint 0.8.0 with FLINT 3.3.1.

```shell
python verify_factorial_counts.py 30 --cross-check
python verify_factorial_counts.py 32 --second-prime-check
```
