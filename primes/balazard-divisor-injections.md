# Divisor injections between adjacent prime-factor counts

Michel Balazard asked for the least positive rank $K_i(x)$ at which every integer of rank $k$ up to $x$ can be assigned a different divisor of rank $k-1$. His three ranks use the number of distinct prime factors $\omega$, the same statistic restricted to squarefree integers, and the number of prime factors counted with multiplicity $\Omega$, in that order. Write $T_i(k)$ for the first integer cutoff where the injection fails. Failure persists at every larger cutoff because all divisors of the original inputs were already available. Thus $K_i(x)=\min\{k\ge1:x<T_i(k)\}$. [Balazard, question 3, p. 28](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf#page=16)

**Theorem.** For every real $x\ge1$,
$$
K_3(x)=1+\lfloor\log x/\log 3\rfloor .
$$
Let $p_j$ be the $j$-th prime. Put $p=p_{2k}$, $H_k=\frac12\sum_{j=1}^{2k}\log p_j$, $S_k=\sum_{j=1}^{2k}\log^2(p/p_j)$ and $U_k=\sqrt{S_k\log(2(k+1))/2}$. Then
$$
H_k-\tfrac32 p^{1/3}\ \le\ \log T_1(k)\ \le\ H_k+U_k,\qquad
H_k\ \le\ \log T_2(k)\ \le\ H_k+U_k.
$$
In particular, both $\log T_i(k)=H_k+O(\sqrt{k\log k})$ for $i=1,2$. Consequently
$$
 K_i(x)=\frac{\log x}{\log\log x}
 \left(1+\frac{1-\log2+o(1)}{\log\log x}\right)
 \quad(i=1,2).
$$
Balazard gave the upper bounds for all three $K_i$, including the displayed second-order constant. The results here supply matching obstructions and locate the transition at fixed rank. Closed formulas for the individual $T_1(k),T_2(k)$ remain open here. [Balazard, §2, pp. 259–260](https://aif.centre-mersenne.org/item/10.5802/aif.1213.pdf#page=6)

## Counting with multiplicity

If $x<3^k$, every rank-$k$ input is even, and division by two gives the injection. If $x\ge3^k$, take the $k+1$ integers $2^a3^{k-a}$, $0\le a\le k$. Their rank-$(k-1)$ divisors all belong to the $k$-element family $2^b3^{k-1-b}$, $0\le b<k$. Hence $T_3(k)=3^k$. The first half is Balazard's division-by-two construction.

Lean verified the matching equivalence at every positive rank and the least-rank formula at every positive integer cutoff. A real cutoff has exactly the same levels as its integer part. The two remaining rank estimates below are proved in prose. [Lean certificate](../lean/BalazardMatching.lean)

The same proof works when all factors must belong to a fixed set of primes with two least elements $s<t$. Every rank-$k$ integer below $t^k$ contains $s$, and the $k+1$ integers $s^a t^{k-a}$ give the obstruction at $t^k$. Thus the first failure occurs at the $k$-th power of the second allowed prime.

## Constructing injections below the transition

For each input $n$ of rank $\omega(n)=k$, fix its entire factor $b$ formed by prime powers of exponent at least two. Let $B$ be the $t$ primes of $b$. Write $n=b\prod_{q\in A}q$, where the $k-t$ primes of $A$ have exponent one. For each fixed $b$, order the primes outside $B$ increasingly and encode $A$ by a binary word, using all primes through $\lfloor x\rfloor$.

Pair each 1, if possible, with the nearest still unpaired 0 to its left. When an unpaired 1 remains, change the rightmost such 1 to 0. The operation divides $n$ by the corresponding prime and preserves $b$. It is injective because the inverse changes the leftmost unpaired 0 back to 1. Indeed, after deleting matched parenthesis pairs, the remaining word has all its 1s before its 0s, and the indicated flip preserves the original pairs. Images from different $b$ stay distinct. This is the downward step in the Greene–Kleitman symmetric chain decomposition. [Greene and Kleitman (1976)](https://scholarship.haverford.edu/mathematics_facpubs/170/)

If the operation is unavailable, all $k-t$ singleton primes have distinct smaller partner primes that divide neither $b$ nor $n$. Their union with $A$ and $B$ consists of $2k-t$ distinct primes. Comparing products gives
$$
 \log n\ \ge\ \frac12\sum_{j\le 2k-t}\log p_j+\frac32\sum_{q\in B}\log q
 \ \ge\ H_k-\tfrac t2\log p+\tfrac32\log(t!).
$$
When $t=0$, this is $\log n\ge H_k$. More precisely, if all $k$ singleton primes have partners, then the $i$-th singleton and its predecessors occupy at least $2i$ positions together with their partners. Thus $T_2(k)\ge\prod_{i=1}^k p_{2i}$. For $t\ge1$, use $\log(t!)\ge t\log t-t$ and $t(1+\log(u/t))\le u$ for $u>0$, with $u=p^{1/3}$. Then $\log n\ge H_k-\frac32p^{1/3}$. These are the two claimed ranges where every input can be matched.

Keeping the individual primes of $B$ also gives
$$
 \log T_1(k)\ge H_k-\frac32\sum_{\substack{q\le p^{1/3}\\q\ {\rm prime}}}\log(p^{1/3}/q).
$$
Indeed, only $q<p^{1/3}$ can contribute a negative term to $\sum_{q\in B}\frac32\log(q/p^{1/3})$. By partial summation and $\pi(y)\ll y/\log y$, the displayed error is $O(p^{1/3}/\log p)$.

## A family with too few possible divisors

Consider the $\binom{2k}{k}$ squarefree products of $k$ of the first $2k$ primes. All their rank-$(k-1)$ divisors belong to a set of size $\binom{2k}{k-1}=\frac{k}{k+1}\binom{2k}{k}$. The same obstruction applies to the unrestricted distinct-factor problem because every divisor of a squarefree input is squarefree.

Choose a uniform pairing of these $2k$ primes and choose one prime from each pair by an independent fair coin. Permutation symmetry gives each $k$-subset the same probability. Write $W$ for the logarithm of the resulting product. Conditional on the pairing, $W-H_k$ is a sum of independent random signs times half the within-pair log differences $\delta_i$. Each squared difference is at most the sum of the two squared distances from $\log p$, since both logs are at most $\log p$. Hence $\sum_i\delta_i^2\le S_k$. From $\cosh z\le e^{z^2/2}$, for $h>0$ we obtain
$$
 \Pr(W-H_k\ge h)\le\min_{\lambda>0}e^{-\lambda h+\lambda^2 S_k/8}
 = e^{-2h^2/S_k}.
$$
This bound also holds without conditioning. At $h=U_k$ at most $1/(2(k+1))$ of the products can reach that threshold. Strictly more than $k/(k+1)$ of the products therefore have log below $H_k+U_k$. Those integers already outnumber all their possible images, proving $\log T_i(k)\le H_k+U_k$.

The prime number theorem gives $p_j\asymp j\log(2j)$. For $j<\sqrt{k}$ the contribution to $S_k$ is $O(\sqrt{k}\log^2 k)=O(k)$. The remaining ratios satisfy $p/p_j\ll k/j$, and $\sum_{j\le2k}(1+\log(2k/j))^2=O(k)$ by integration. Thus $S_k=O(k)$. Finally, averaging $\log p_j=\log j+\log\log j+o(1)$ gives
$$
 H_k=k(\log k+\log\log k+\log2-1+o(1)).
$$
To invert this estimate, put $L=\log x$, $B=\log L$, and take $k=(L/B)(1+c/B)+O(1)$. Then $H_k=L+(c+\log2-1+o(1))L/B$. For $c>1-\log2$ there is an injection at this rank. For $c<1-\log2$ all ranks up to this rank fail for large $x$: both $H_k$ and the upper error $U_k$ are increasing. Taking $c$ on either side yields the stated asymptotic without assuming that the matchability of different ranks is monotone.

## Small exact cutoffs

| Rank $k$ | Distinct $T_1(k)$ | Squarefree $T_2(k)$ | Multiplicity $T_3(k)$ |
| ---: | ---: | ---: | ---: |
| 1 | 3 | 3 | 3 |
| 2 | 20 | 21 | 9 |
| 3 | 260 | 357 | 27 |
| 4 | 5,355 | 8,151 | 81 |
| 5 | 173,420 | 286,143 | 243 |

The checker inserts each new integer with its full set of rank-$(k-1)$ divisors, augments the matching when possible, and verifies the complete prior matching and a deficient family at the first failure. [Python verification](check_injection_thresholds.py)
