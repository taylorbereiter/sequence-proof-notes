# An exact reduction for Balazard's divisor matchings

Balazard asked for the least positive rank $K_i(x)$ at which the integers up to $x$ of rank $k$ can be assigned distinct divisors of rank $k-1$. Here $i=1$ counts distinct prime factors on all integers, and $i=2$ counts them on squarefree integers. Let $T_i(k)$ denote the first integer cutoff where the rank-$k$ assignment fails. A family with too few eligible divisors remains deficient as the cutoff grows. Consequently
$$
K_i(x)=\min\{k\ge1:T_i(k)>x\}.
$$
We give an exact recursion for both $T_i$. For squarefree integers we also replace the matching by one weighted calculation two ranks lower. [Balazard, question 3, p. 28](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.17.pdf#page=16)

## Retaining large prime powers

Fix either $i$, write $T=T_i$, and factor every input into its complete prime-power blocks $q_1>\cdots>q_k$ in decreasing numerical order. These are just primes when $i=2$. We have $T(1)=3$. Set $T(0)=1$ as a convention. Given the previous cutoffs, retain only the rank-$k$ inputs satisfying
$$
 q_1\cdots q_t\, T(k-t)\le x\qquad(1\le t\le k).                 \tag{1}
$$
The original matching exists **if and only if** the inputs satisfying (1) can be matched to distinct rank-$(k-1)$ divisors. A cutoff $X\ge x$ can replace $x$ on the right of (1) throughout the reduction, provided the inputs are still restricted to $n\le x$. This permits a single pass in increasing $n$ through a set computed at $X$.

Indeed, for every omitted input let $t$ be the first failed test. Since $n\le x\le X$, $t<k$. Keep the first $t$ blocks $Q=q_1\cdots q_t$, and apply a fixed lower-rank injection to the remaining integer $n/Q$ at cutoff $X/Q<T(k-t)$. Multiply its image by $Q$. The result divides $n$ and has rank $k-1$, and its $t$ largest blocks are still the original blocks of $Q$. Therefore the output recovers the first failed test and the preserved blocks. The lower-rank injection then recovers the residual input. Outputs of separately omitted groups are thus disjoint. Every divisor of a retained input passes all the tests through $k-1$, since taking a divisor can only decrease the product of its $t$ largest blocks. Its image cannot collide with any omitted group's image. This proves the equivalence.

In particular, the largest block in the retained calculation is at most $X/T(k-1)$. The remaining bounds cut down the allowable products at every subsequent depth.

## Odd squarefree inputs and their double divisors

For a family $F$ of $k$-subsets of a finite ordered set, write $\partial F$ for its family of all $(k-1)$-subsets and $\partial^2F=\partial(\partial F)$. The shadow of the family of empty sets is empty. Call a family *shifted* if replacing any selected element by a smaller unselected element stays in the family. The prime supports of squarefree integers up to $x$ form a shifted family at each rank. This also holds after imposing (1), since each decreasing-order statistic can only decrease under a shift.

**Lemma.** Let $A$ be any shifted $k$-uniform family on a ground set with smallest element 1, and put $A_0=\{S\in A:1\notin S\}$. The maximum Hall deficiency of the ordinary shadow equals that of the double shadow on $A_0$:
$$
\max_{F\subseteq A}(|F|-|\partial F|)
=\max_{G\subseteq A_0}(|G|-|\partial^2G|).
\tag{2}
$$
Both maxima include the empty family. Thus a squarefree matching exists precisely when odd squarefree rank-$k$ inputs can be assigned different odd divisors two ranks lower, for $k\ge2$.

For the forward bound, take a maximizing $F$ and shift it fully. Each coordinate shift preserves cardinality and inclusion in $A$ and cannot increase its shadow. One way to see the last property is $\partial C_{ij}(F)\subseteq C_{ij}(\partial F)$: a shadow set containing $j$ but not $i$ after compression has both it and its $i$-replacement in the old shadow, and a new shadow set containing $i$ comes from a set with its $j$-replacement in the old shadow. Sets containing both or neither were already present in the old shadow. Nontrivial shifts strictly decrease the sum of all selected indices, so the process stops. This shadow property is classical. [Kalai, §2 on shifting and shadows](https://math1.math.huji.ac.il/~kalai/japan.pdf)

Write the shifted $F$ as $G\cup(\{1\}*D)$, where the star adjoins 1 to every set in $D$. Shifting ensures $\partial G\subseteq D$. The shadow is $D\cup(\{1\}*\partial D)$, so
$$
 |F|-|\partial F|=|G|-|\partial D|\le |G|-|\partial^2G|.
$$
Conversely, for arbitrary $G\subseteq A_0$, the family $G\cup(\{1\}*\partial G)$ lies in $A$ and has deficiency exactly $|G|-|\partial^2 G|$. This proves (2). At rank one a second prime already forces failure. At rank two there is one candidate odd divisor of rank zero, namely 1. Hence the second attainable product of two distinct odd primes gives $T_2(2)=21$.

## A weighted test on rank $k-2$

Let $k\ge3$. The following calculation uses only $(k-2)$-subsets $U$ of odd primes that satisfy the tests (1) through $t=k-2$. Order these subsets componentwise, writing their entries increasingly. This domain is a down-set. For each $U$, calculate the integer
$$
 w_x(U)=\#\{a<b<\min U:\ a,b\text{ odd primes},\
                   ab\textstyle\prod_{p\in U}p\le x\}-1 .
$$
The maximum matching deficiency of the full rank-$k$ input is
$$
 \max_{B\ {\rm down\mbox{-}set}}\ \sum_{U\in B} w_x(U).
\tag{3}
$$
Here the bounds (1) used in defining the domain are taken at $x$.

To prove this, a maximizing $G$ on the right of (2) can itself be shifted among odd primes, since shifting twice cannot increase its double shadow. Its double shadow $B$ is a down-set. Among all $(k-2)$-subsets of any odd $k$-set $S$, the componentwise largest is its tail $U$ after removing its two smallest elements. All the double divisors of $S$ therefore lie in $B$ precisely when $U\in B$. For each tail, exactly $w_x(U)+1$ source sets have this tail, including the full input and kernel bounds: the cut through $k-2$ is already imposed, and the next test is automatic from $a\ge3=T_2(1)$. Taking every such source can only increase its deficiency against $B$. Conversely, for any down-set $B$, the sources with tails in $B$ have at most $|B|$ distinct double divisors. This proves (3). The exact deficiency in the retained kernel equals that of the unrestricted family because the omitted sources carry a disjoint saturation and no divisor of the kernel lies among its outputs.

At rank three the down-sets are ordinary prefixes of the odd primes. At higher ranks (3) is a maximum-weight closure problem. A graph needs one vertex per allowed tail and an arc to each immediate predecessor. Give those arcs capacity $1+\sum_U\max(w_x(U),0)$, connect positive weights to a source and negative weights to a sink with their absolute capacities, and subtract the minimum cut from the total positive weight. This computes (3) without generating any rank-$k$ source integer. The network construction is due to Picard. [Picard (1976)](https://doi.org/10.1287/mnsc.22.11.1268)

## Exact checks

| Rank | Distinct $T_1(k)$ | Squarefree $T_2(k)$ | Weighted squarefree vertices at $T_2(k)$ |
|---:|---:|---:|---:|
| 1 | 3 | 3 | — |
| 2 | 20 | 21 | — |
| 3 | 260 | 357 | 6 |
| 4 | 5,355 | 8,151 | 21 |
| 5 | 173,420 | 286,143 | 112 |
| 6 | 7,202,013 | 13,441,645 | 613 |
| 7 | 359,607,105 | 759,170,555 | 2,698 |
| 8 | 22,178,139,412 | 51,136,200,753 | 14,039 |

An augmenting-path search over the retained inputs verifies all these thresholds. An independently implemented weighted-closure calculation verifies both $T_2(k)-1$ and $T_2(k)$ for $3\le k\le8$, returning deficiencies 0 and 1 respectively. For example, at $k=6$, $x=13,441,645$, the full 613-tail down-set has weight 1; every principal down-set in this retained domain has weight at most $-1$. Its four maximal tails, written as primes, are $(19,29,31,37),(17,29,31,41),(19,23,31,43),(17,23,37,43)$. Thus a test of individual principal down-sets misses this boundary. [Prime-power search](divisor_kernel.py) · [Independent squarefree check](odd_shadow.py)

These recursions decide any given cutoff and rank. They do not give an elementary closed formula for the two threshold sequences or decide the separate log-concavity question.
