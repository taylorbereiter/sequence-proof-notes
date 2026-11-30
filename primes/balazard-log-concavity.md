# Exactly 77 cutoffs have log-concave counts of prime factors with multiplicity

In 1990 Michel Balazard asked whether three distributions of the number of prime factors are log-concave. We answer the part concerning $\Omega(n)$, which counts prime factors with repetition. Put $\Omega(1)=0$ and define $S_k(x)$ as the number of positive integers $n\le x$ with $\Omega(n)=k$. Log-concavity requires $S_k(x)^2\ge S_{k-1}(x)S_{k+1}(x)$ at every interior rank. [Balazard, *Quelques exemples de suites unimodales en théorie des nombres*, question 2, printed p. 27](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf#page=15)

**Theorem.** For a positive integer cutoff $x$, the distribution is log-concave at exactly 77 cutoffs. They form the following inclusive intervals and singletons.

$$
\begin{gathered}
1\!-\!15,\quad 18\!-\!24,\quad 27\!-\!31,\quad 36\!-\!39,\quad 42\!-\!47,\quad 54\!-\!59,\quad 63,\\
72\!-\!74,\quad 84\!-\!95,\quad 112\!-\!119,\quad 176\!-\!179,\quad 184\!-\!185,\quad 189\!-\!191,\quad 224 .
\end{gathered}
$$

The first failure is visible by hand at $x=16$. The six integers with exactly two prime factors are $4,6,9,10,14,15$. The two with three are $8,12$, and $16$ alone has four. Thus the required inequality at rank three would be $2^2\ge6\cdot1$. The theorem also rules out log-concavity for **every** $x\ge225$. Lean independently verified these three counts and the strict failure at 16. [Lean certificate](../lean/BalazardLogConcavity.lean)

## Why a finite computation covers every cutoff

Write $2^m\le x<2^{m+1}$. We use the top five ranks $m-j$, $0\le j\le4$. For $m\ge13$, every integer counted at one of these ranks is even. Indeed an odd integer there would be at least $3^{m-4}$, whereas $3^9=19683>2^{14}$ and the ratio $3^{m-4}/2^{m+1}$ increases with $m$. Division by two now gives a bijection, including when $x$ is odd:

$$
 S_{m-j}(x)=S_{m-1-j}(\lfloor x/2\rfloor),\qquad 0\le j\le4 .
$$

The inverse doubles the integer. The binary exponent of the new cutoff is $m-1$. Repeating this reduction preserves the five counts in order and ends at a cutoff between 4096 and 8191. It therefore suffices that these five counts violate log-concavity at each of those 4096 cutoffs. This uses the same division-by-two observation that Balazard used in his work on unimodality. [Balazard, *Unimodalité de la distribution du nombre de diviseurs premiers d’un entier*, p. 256](https://www.numdam.org/item/10.5802/aif.1213.pdf#page=3)

## The finite check

For each prime power $p^a\le8191$, add one to the rank of every multiple of $p^a$. Each prime factor of each integer is then counted with its full multiplicity. Start with zero counts and increase the appropriate rank by one as the cutoff passes each successive integer, including 1. Testing the adjacent triples gives exactly the 14 intervals and singletons above. In the final block the smallest failing center among ranks 9, 10 and 11 is distributed as follows.

| Failing center | Number of cutoffs from 4096 through 8191 |
|---:|---:|
| 9 | 1,200 |
| 10 | 1,920 |
| 11 | 976 |

The sum is 4,096. Together with the bijection this proves the theorem. An independently written implementation using trial factorization reproduced the entire list and the three counts. [Reproducible Python check](check_balazard_log_concavity.py)

Balazard proved eventual unimodality, a weaker inequality about the direction in which the counts change. His question also asks about distinct prime factors and squarefree integers. Those two distributions require separate arguments. This manuscript gives the classification for factors counted with repetition. The work and internal verification were AI-assisted with OpenAI Codex.
