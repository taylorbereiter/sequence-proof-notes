# The exceptional case for large numeral bases

Write $A=b^{n-1}$. In the base-$b$ version of A113599 the initial value has $n$ digits, and permutation values may begin with zero. The fixed-base proof identifies the first multiple strictly above $A$ for $n\ge\max(1000,b+1)$. For all $n\ge1000$, a single case accounts for the dependence on $b$.

Suppose $n=p\le b$ is prime and $b$ has order $p-1$ modulo $p$. Then the least qualifying multiple is

$$
A+b+t,\qquad t\in\{0,\ldots,p-1\},\qquad t\equiv-1-b\pmod p.
$$

Indeed, $A\equiv1\pmod p$. For $0<r<b$, a multiple $A+r$ must have $r\equiv-1\pmod p$, and $r$ is one base-$b$ digit. Placing the leading 1 at exponent $i$ and the digit $r$ at $j$ gives divisibility only if $b^i=b^j\pmod p$. Among distinct positions $0,\ldots,p-1$ this forces $\{i,j\}=\{0,p-1\}$. There are only two orders. The first multiple with offset at least $b$ has offset $b+t$. Since $b$ is a primitive root modulo $p>3$, it is congruent to neither zero nor minus one, so $1\le t\le p-2$. Thus $A+b+t$ has the three nonzero digits $1,1,t$.

Restrict positions to $0,\ldots,p-2$, so their phases $b^i\bmod p$ run bijectively through $\mathbb F_p^\times$. For each ordered pair $x,y\in\mathbb F_p^\times$ there is a unique $z\in\mathbb F_p$ with $x+y+tz=0$. Excluding $z=0$ or any equality among $x,y,z$ costs at most $4(p-1)$ pairs. Each resulting numeral is counted at most six times. Hence there are at least $(p-1)(p-5)/6\ge p$ distinct divisible rearrangements, establishing the claim.

For the other cases the original proof's estimates depend only on $n$: the suffix needs at most $1+\log_2 n$ digits, and a divisor of $n$ supported on primes of $b$ divides $b^e$ for some $e\le\log_2 n$. If the coprime part is two, two equal digits 1 at any two positions at least $e$ give a multiple. In the primitive-prime case with $p>b$, a nonzero digit $a$ distinct from 1 satisfies $1+a\le b<p$, as required to place the two digits at distinct phases. Thus the original first-strict-multiple formula applies to all remaining pairs $n\ge1000, b\ge2$.
