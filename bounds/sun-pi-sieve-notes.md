# The prime-counting function at n−p through one billion

**Exact finite verification, 29 November 2026.** For every integer $1\le n\le10^9$ we checked primes $p<n$ with $t=n-p$ positive, using three conditions on the usual prime-counting function $\pi(t)$.

| Condition on $\pi(n-p)$ | Verified counts through $10^9$ |
| --- | --- |
| Prime | Zero at $n=1,2,3,4$. One at $5,12,26,27,32,68$. At least two everywhere else. |
| Perfect square | Zero at $n=1,2$. One at $3,5,6,7,8,16,17,22,23,148,149$. At least two everywhere else. |
| Triangular number, including zero | A witness for every $n\ge3$. Zero at $n=1,2$. |

The prime and square exception lists are due to Zhi-Wei Sun. His 2016 preprint reports that he checked square positivity to $5\cdot10^8$. This exceeds the $1.5\cdot10^7$ figure on the OEIS sequence page. Our program searched all inputs up to twice the published paper's explicit cutoff, and also verified the listed singleton cases. These are bounded computational results for the two sequences. [Sun, Remark 2.22](https://arxiv.org/pdf/1402.6641) · [OEIS A237705](https://oeis.org/A237705) · [OEIS A237706](https://oeis.org/A237706)

**Why the verifier suffices.** Compute $\pi(t)$ for all $1\le t\le32768$ with an Eratosthenes sieve. For each of the three predicates build the maximal disjoint integer ranges $[a,b]$ of eligible offsets in this finite list. At a given $n$, the offsets in a single range yield exactly the primes in $[n-b,n-a]$. Each million-input block maintains an independent segmented prime sieve, with $32768$ preceding values for overlap, and a prefix sum for exact interval counts. Negative integers, zero and one have prime indicator zero. Counts from separate ranges add because the witnesses are distinct. The search stops processing an input as soon as it proves the target lower bound. An input remaining below that threshold is checked against all ranges. Every such input was at most 149, so its window includes every possible positive offset and its count is exact. This verifies the table, while restricting the computation to small candidate offsets even near $10^9$.

Run `python sun_pi_sieve.py 1000000000` in an environment with NumPy. The resulting assertion compares the entire residual lists against the table. The corresponding questions above a billion remain open. The floor-of-a-square-root theorems in the other notes concern different functions.
