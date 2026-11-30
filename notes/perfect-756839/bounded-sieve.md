# Trial factors for the 32nd even perfect number

The [inverse-divisor-sum classification](../a354073-32nd-perfect.md) proves the equivalence with the prime candidates tested here.

Let $P=756839$, $M=2^P-1$ and $N=2^{P-1}M$. The inverse-divisor-sum reduction for this perfect number asks which integers $Q_j=M2^j-1$ are prime. The admissible exponents are $j=P-1-\sum_{d\in D}d$, where $D$ is a subset of the 31 smaller Mersenne-prime exponents. Exhaustive trial division through $2^{32}-1$ leaves **18,537** admissible exponents. The smallest is 52,513 and the largest is 756,833. The existence of a divisor-sum preimage of $N$ remains open here. [Krizek's question](https://oeis.org/A354072) · [Mersenne-prime exponents](https://www.mersenne.org/primes/)

## Two necessary conditions

For any odd Mersenne-prime exponent $P$ and $j\ge2$, reduction modulo $2^{P-1}-1$ gives

$$
\gcd(Q_j,2^{P-1}-1)=\gcd(2^j-1,2^{P-1}-1)=2^{\gcd(j,P-1)}-1.
$$

Thus primality requires $\gcd(j,P-1)=1$.

Primality also requires $j\equiv1\bmod 2^{v_2(P+1)}$. Otherwise put $t=v_2(j-1)<v_2(P+1)$ and $F=2^{2^t}+1$. Both $2^{P+1}\equiv1$ and $2^{j-1}\equiv-1\bmod F$, since $2^{t+1}\mid P+1$ and $(j-1)/2^t$ is odd. Hence $Q_j=2^{j-1}(2^{P+1}-2)-1\equiv0\bmod F$. This gives a proper divisor, since $2^t\le (P+1)/2$.

Here $v_2(P+1)=3$. Factors 3, 5 and 17 cover the exponents $j$ congruent to 0 modulo 2, 3 modulo 4, and 5 modulo 8, respectively. Exactly 88,004 admissible exponents are congruent to 1 modulo 8.

## Complete bounded sieve

There are 704,049 distinct admissible exponents, including 352,023 odd exponents. For each odd prime $q\le2^{32}-1$, write every odd $j$ in the range as $L+2(bS-a)$, with $L=52501$, $S=600$, $0\le a<S$ and $b=\lceil(j-L)/(2S)\rceil$. Then $q\mid Q_j$ precisely when

$$
 (M2^L)(4^S)^b\equiv 4^a\bmod q .
$$

The program stores the $S$ residues on the right and checks each possible $b$ on the left. If a stored power first returns to 1 before $S$, its exponent is the order of 4 modulo $q$. In that case the program marks the matching residue class directly. A segmented Eratosthenes sieve supplies all primes. The smallest trial factor for each eliminated odd exponent is retained, along with a zero for each survivor.

| Prime factors tested through | Remaining exponents |
| ---: | ---: |
| 100 | 70,896 |
| 10,000 | 44,274 |
| 1,000,000 | 29,708 |
| 5,000,000 | 26,688 |
| 100,000,000 | 22,309 |
| 1,000,000,000 | 19,853 |
| 4,294,967,295 | 18,537 |

The 190,965-byte certificate stores one unsigned 32-bit little-endian integer per achievable odd exponent, in increasing order, compressed with zlib. The independent Python checker reconstructs the exponents with an integer bitset and verifies $M2^j\equiv1\bmod q$ for all 333,486 nonzero entries. These explicit divisors suffice to prove the upper bound. The exhaustive sieve establishes the exact count of exponents passing this factor bound.

Verify the packaged certificate with Python 3.

~~~
python check_factors.py factors.bin.zlib
~~~

The sweep was tested with Rust 1.97.1 and Python 3.11.9. Its third argument selects the number of worker threads. The Python command then constructs and verifies the certificate.

~~~
rustc -O bounded_sieve.rs -o bounded_sieve
./bounded_sieve 3 4294967295 12 divisors.txt
python check_factors.py rebuilt.bin.zlib divisors.txt
~~~

Two runs, one split into four prime intervals and one covering the full interval with a different worker count, produced byte-identical certificates. The distributed certificate has SHA-256 digest
$\texttt{cf17ae97edeaec4b1de50c687c0cd6aeaaee34024c5605d217141d67e36784f9}$.
