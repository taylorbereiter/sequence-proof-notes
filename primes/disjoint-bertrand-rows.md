# A partition of the primes into infinite Bertrand rows

Pontus von Brömssen's array starts each row at the least prime absent from all earlier rows. After a prime $t$, the row takes the largest prime strictly between $t$ and $2t$ that belongs to no earlier row. The definition inserts zero when this choice fails. In January 2025 von Brömssen asked whether a zero ever occurs and showed that, if every row continues, the first column consists of the Ramanujan primes. [Original question, A380277](https://oeis.org/A380277)

**Theorem.** Every row continues indefinitely. The rows partition the primes, and row $n$ starts at the $n$th Ramanujan prime.

### What happens to a prime count when a row is removed

For a set $S$ of primes and a real $x\ge1$, write

$$
 W_S(x)=\#\{p\in S:x/2<p\le x\},\qquad
 F_S(x)=\min_{y\ge x}W_S(y).
$$

The minimum exists because the counts are nonnegative integers. Write $W,F$ for the full set of primes.

Suppose $B$ is an infinite row built greedily in $S$ starting at $b$. We claim that

$$
 F_{S\setminus B}(x)=F_S(x)-1\qquad(x\ge b).
$$

Every window $(z/2,z]$ with $z\ge b$ meets $B$. Indeed, the last row term $v\le z$ has a successor greater than $z$ and less than $2v$. This gives the upper bound after taking minima.

For the reverse bound fix $z\ge x$. If exactly one row term is in the window, the remaining count is $W_S(z)-1\ge F_S(x)-1$. If at least two occur, let $u,v$ be the last two. Then $u>z/2$, so $y=2u>z$. By the greedy choice of $v$, there is no member of $S$ in $(v,2u]$, since $2u$ is composite. Moving the window from $z$ to $y$ therefore adds no primes. At $y$ its only row term is $v$. Thus

$$
 W_{S\setminus B}(z)\ge W_{S\setminus B}(y)=W_S(y)-1\ge F_S(x)-1 .
$$

### A comparison for the full set of primes

For every prime $p$ other than $3$ and $5$ we have

$$
 W(y)\ge W(p)\qquad(y\ge2p).
$$

Here is an explicit proof. Take $T=2^{15}=32768$. Rosser and Schoenfeld proved $\pi(z)>z/\log z$ for $z\ge17$ and $\pi(z)<(z/\log z)(1+3/(2\log z))$ for $z>1$. For $z\ge T$ the last factor is less than $23/20$ since $\log T>10$. [Rosser and Schoenfeld, *Approximate formulas for some functions of prime numbers*, (3.2) and (3.5)](https://doi.org/10.1215/ijm/1255631807)

If $p\ge T$, the upper bound at $p$ and the lower bound at $p/2$ give $W(p)<(13/20)p/\log p$. For $y\ge2T$, $\log y/\log(y/2)\le16/15$. Hence

$$
 W(y)>\left(1-\frac{23}{40}\frac{16}{15}\right)\frac{y}{\log y}
 =\frac{29}{75}\frac{y}{\log y}.
$$

For $y\ge2p$ and $p\ge T$, the increase of $y/\log y$ and the inequality $\log(2p)/\log p\le16/15$ give $W(y)>(29/40)p/\log p>W(p)$.

For smaller $p$, an exact sieve gives $\max_{1\le m\le T} W(m)=1615$. For all $y\ge2T$ our lower bound is at least $(29/40)T/\log T>1615$ (use $\log T<11$). For each prime $p<T$ the verifier computes the minimum of $W(m)$ over the integers $2p\le m\le2T$ and compares it with $W(p)$. The only failures are $3$ and $5$. This covers real $y$ as well, because the count changes only at integer endpoints. [Finite certificate](check_disjoint_bertrand.py)

### Existence and identification of each row

The first row is infinite by Bertrand's postulate and begins $2,3,5,7$. Suppose the first $k\ge1$ rows are infinite, and write $S$ for the remaining primes. Repeated use of the removal identity gives $F_S(x)=F(x)-k$ once $x$ reaches the last of those row starts. The displayed lower bound for $W(y)$ implies $F(x)\to\infty$. Thus $S$ is infinite and has a least element $p$. All row starts increase, and $p$ is neither $3$ nor $5$.

At $p$, each earlier row has exactly one term in $(p/2,p]$. It has at least one because its row is infinite. If it had two, consecutive terms $u<v<p$ in that window would satisfy $u<p<2u$. The available prime $p$ would have been a larger admissible successor than $v$. Every prime below $p$ belongs to an earlier row, so $W(p)=k+1$.

Throughout $p\le y<2p$, the window contains $p$ and at least one prime from each of the $k$ disjoint earlier rows. For $y\ge2p$ the comparison just proved gives $W(y)\ge W(p)=k+1$. Consequently $F(p)=k+1$ and $F_S(p)=1$. For every $t\in S$ with $t\ge p$, the window $(t,2t]$ therefore contains a member of $S$. Its right endpoint is composite, so there is a valid successor strictly between $t$ and $2t$. Induction constructs the whole row and then every subsequent row.

The $n$th Ramanujan prime is the least integer $r$ for which $W(y)\ge n$ for all $y\ge r$. For the seed $p$ of row $k+1$ we have proved this property at $p$, while $W(p-1)=W(p)-1=k$ because $p$ is odd. The first row starts at $2=R_1$. This proves the first-column assertion. Every prime eventually occurs, since the increasing row starts are unbounded and each is the least unused prime. [Ramanujan-prime definition](https://arxiv.org/abs/0907.5232)

### Growth within a single row

In every fixed row $t_1,t_2,\ldots$, the sequence $t_j/2^j$ decreases to a **positive** limit. The upper bound follows from the rule $t_{j+1}<2t_j$. To prove positivity, induct on the number $k$ of earlier rows, also proving that every sufficiently late step in each row has growth factor greater than $3/2$.

Use Axler's prime interval estimate from the [companion proof](prime-array-limits.md). For large $t$ write $d=c/\log^2t$, with $c$ as in that estimate, and set $y=2t/(1+d)^{k+1}$. Since $k$ is fixed, eventually $y>3t/2$. Divide $(y,2t]$ into $k+1$ consecutive intervals of the form $(z,z(1+d)]$. Each contains a prime, since $z>t$ and $c/\log^2 z\le d$. The intervals are disjoint, and $2t$ is composite.

Take $t$ large enough that all terms of the earlier rows in this window belong to their tails with growth factor greater than $3/2$. Its endpoint ratio is below $4/3$, so at most one prime from each earlier row can occur in it. At least one of the $k+1$ primes is still available. The same argument with $k=0$ starts the induction. For $t=t_j$ this proves $t_{j+1}>y>3t_j/2$ eventually, as required. Moreover

$$
 0<\log(2t_j/t_{j+1})<(k+1)\log(1+d)\le (k+1)c/\log^2t_j .
$$

The right-hand side is summable because $\log t_j$ grows at least linearly in $j$ beyond a fixed index. The logarithm of $t_j/2^j$ consequently has a finite lower bound, proving the claim.

Von Brömssen introduced the array and gave the conditional first-column argument. The proof above supplies the missing existence result. Shevelev earlier studied a related sieve in which different rows may visit the same prime. [Von Brömssen's array and comments](https://oeis.org/A380277) · [Shevelev, *Ramanujan and Labos primes, their generalizations, and classifications of primes*, §6](https://cs.uwaterloo.ca/journals/JIS/VOL15/Shevelev/shevelev19.pdf)
