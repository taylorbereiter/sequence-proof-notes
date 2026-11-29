# The ordinary supercongruence for A376466

Peter Bala conjectured two cubic supercongruences for A376466. This note proves the one at ordinary indices. For every prime $p\ge5$, positive integer $N$ divisible by $p$, and $e=v_p(N)$,

$$
                 B(N)\equiv B(N/p)\pmod {p^{3e}} .
$$

Here $B$ is the sequence in Bala's September 2024 entry. The project rbajaj5/a183068-supercongruence posted a proof draft for the same full ordinary theorem and its scaled kernel congruence (8b) on August 17, 2026. That draft uses a three-term Legendre recurrence and simultaneous induction. The proof below gives an independent derivation by summation by parts in both summation indices. It also gives separate congruences for the individual scaled double-sum terms. [Bala's OEIS entry](https://oeis.org/A376466) · [Earlier proof and date, pull request 118](https://github.com/rbajaj5/a183068-supercongruence/pull/118) · [Earlier manuscript at its deposited commit](https://github.com/rbajaj5/a183068-supercongruence/blob/a1fb5ba98798d258d669a18dcc11bc4e4b425f69/related-results/A376466OrdinaryTower.md)

The project's companion note supplied the signed convolution used below and gave a counterexample to the shifted conjecture at $p=5$, $n=2$, $r=1$. This AI-assisted proof draft has undergone a separate AI review. The included verifier compares the summands with the original OEIS definition through $N=32$ and checks individual and aggregated congruences for 45 pairs $(p,N)$ with $N\le625$. [Companion note, Lemma 7 and shifted counterexample](https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/A376AperyCompanionReduction.md) · [Exact-arithmetic verifier](check_a376466.py)

## The two indices

Write $M=N/p$. For $t\ge0$ put

$$
 A_N(t)=(-1)^t\binom{N-1}{t}=\prod_{i=1}^t(1-N/i),\qquad
 U_N(t)=\binom{N+t}{t}=\prod_{i=1}^t(1+N/i),\qquad
 Q_N(t)=\binom{N+t-1}{t}.
$$

Subscripts are omitted when the parameter is $N$. The values are integers, including $A(t)=0$ for $t\ge N$. For $t>0$, $Q(t)=(N/t)U(t-1)$. The row $T_N(k)=\operatorname{A108625}(N-1,k)$ in Bala's definition has the convolution

$$
       T_N(k)=\sum_{j=0}^k Q(j)^2 A(k-j).
$$

Indeed its generating function as given by the OEIS binomial formula is $(1-x)^{-N}\sum_{i=0}^{N-1}\binom{N-1}{i}^2x^i$. Euler's transformation of the hypergeometric series with parameters $(N,N;1)$ rewrites this as $(1-x)^{N-1}\sum_{j\ge0}Q(j)^2x^j$, giving the identity. This is equation (35) of the companion note.

In the defining sum for $B(N)$ the $k=0$ term is $(-1)^N$. For $k\ge1$ the contribution of $(k,j)$ is

$$
 F_N(k,j)=(-1)^{N-1}\frac Nk A(k-1)U(k)^2 Q(j)^2 A(k-j),
 \qquad 0\le j\le k\le N.                                      \tag{1}
$$

Although $N/k$ can be nonintegral, its product with $A(k-1)$ is a signed binomial coefficient. The outer factor in (1), through $U(k)^2$, is integral and has valuation at least $(e-v_p(k))_+$, with $x_+=\max(0,x)$. Similarly $v_p(Q(j))\ge(e-v_p(j))_+$ for $j>0$.

## Harmonic prefixes

Work in $\mathbb Z_{(p)}$. For $s\ge1$ set $H_s(t)=\sum_{1\le i\le t,\,p\nmid i}i^{-s}$. If $p^b\mid t$ with $b\ge1$, then

$$
 v_p(H_1(t))\ge2b,\qquad v_p(H_2(t))\ge b.                    \tag{2}
$$

For the second bound, multiplication by $2$ permutes the unit residue classes modulo $p^b$ and $2^2-1$ is a unit. For the first, pair $i$ with $t-i$. Twice the reciprocal sum is $t\sum_i1/(i(t-i))$ over the units. The sum after $t$ is congruent to $-H_2(t)$ modulo $p^b$. At $b=0$ both bounds follow from integrality.

We need a translated interval. For $p\mid k,j$, $0<j\le k$, write $f=v_p(k)$ and $g=v_p(j)$. Then

$$
 v_p\bigl(H_1(k)-H_1(k-j)\bigr)\ge g+\min(f,g).                \tag{3}
$$

If $g\le f$, both endpoints are divisible by $p^g$ and (2) applies. If $g>f$, put $t=k-j$, so $v_p(t)=f$. Splitting $H_1(j+t)$ at $j$ and translating the remaining length-$t$ interval gives

$$
 H_1(k)-H_1(j)-H_1(t)=
 \sum_{\substack{1\le u\le t\\p\nmid u}}\left(\frac1{j+u}-\frac1u\right)
 \equiv -jH_2(t)\pmod {p^{2g}} .
$$

Now use $v_p(H_2(t))\ge f$ and $v_p(H_1(j))\ge2g$.

## Unit outer indices

When $p$ divides neither $k$ nor $j$, the factors $N/k$ and $Q(j)^2$ in (1) give valuation at least $3e$. For the remaining unit $k$, fix $j$ divisible by $p$, allowing $j=0$, and put $h=\min(e,v_p(j))$ with $v_p(0)=+\infty$. The factor $Q(j)^2$ has valuation at least $2(e-h)$. Set

$$
             W(k)=A(k)U(k)^2 A(k-j)\qquad (j\le k\le N).
$$

For $k>j$, $f=v_p(k)$, we claim

$$
               v_p(W(k)-W(k-1))\ge 2(h-f)_+.                 \tag{4}
$$

If $f\ge h$ this is integrality. Otherwise $v_p(k-j)=f$ and the product step from $W(k-1)$ to $W(k)$ is $(1-N/k)(1+N/k)^2(1-N/(k-j))$. Its linear term is $-Nj/[k(k-j)]$, of valuation at least $2h-2f$, including its exact vanishing at $j=0$. Terms of degree at least two in $N$ have valuation at least $2(e-f)$. This proves (4).

Finite summation by parts now gives, for $s=1,2$,

$$
 v_p\!\left(\sum_{\substack{j<k\le N\\p\nmid k}}W(k)/k^s\right)
 \ge \begin{cases} 2h,&s=1,\\ h,&s=2.\end{cases}              \tag{5}
$$

Indeed the endpoint terms involve $H_s(j)$ and $H_s(N)$, bounded by (2). Each interior difference $W(k)-W(k-1)$ multiplies $H_s(k-1)$. When $p\mid k$, this prefix equals $H_s(k)$, whose valuation is at least $2f$ or $f$ respectively. When $p\nmid k$, (4) already gives $2h$. Combining these bounds proves (5).

At unit $k$, $A(k-1)=A(k)/(1-N/k)$. Modulo $p^{3e}$ the factor $(N/k)/(1-N/k)$ is $N/k+N^2/k^2$. Thus, after summing for this fixed $j$, the two terms in (5), with their respective prefactors, have valuations at least $e+2(e-h)+2h=3e$ and $2e+2(e-h)+h\ge3e$. This settles all unit $k$.

## Scaled outer indices

Fix $1\le k\le N$ with $p\mid k$, put $f=v_p(k)$ and $h_0=\min(e,f)$. First sum the terms with $p\nmid j$. Their inner sum, after extracting $N^2$, is $\sum_{p\nmid j}W_j/j^2$ for $1\le j\le k$, where $W_j=U(j-1)^2 A(k-j)$. It has valuation at least $h_0$. To see this, apply summation by parts with prefix $H_2(j)$. The endpoint $H_2(k)$ has valuation at least $f$. For $1\le j<k$, if $v_p(j)\ge h_0$, the prefix supplies $h_0$. Otherwise $a=v_p(j)<f$ implies $v_p(k-j)=a$. The two factors change via

$$
 U(j)-U(j-1)=(N/j)U(j-1),\qquad
 A(k-j-1)-A(k-j)=(N/(k-j))A(k-j-1).
$$

The difference $W_{j+1}-W_j$ therefore has valuation at least $e-a$, and the prefix supplies at least $a$. Restoring $N^2$ and the outer factor gives $2e+h_0+(e-f)_+=3e$.

For the remaining terms, $p\mid k,j$ with $j>0$, set $g=v_p(j)$ and $d=\min(f,g)$. Split every finite product in (1) into its indices divisible by $p$ and its unit indices, writing $Q(j)=(N/j)U(j-1)$. The former factors and rational prefactors give exactly $F_M(k/p,j/p)$, since $p$ is odd. The latter give a multiplicative unit $V$ with

$$
 \log V =
 N\bigl(H_1(k)-H_1(k-j)+2H_1(j)\bigr)
 + \text{terms of degree at least two in }N.                    \tag{6}
$$

The upper limits $k-1,j-1$ may be replaced by $k,j$ inside the unit sums. In degree two the logarithm is a linear combination over $\mathbb Z_{(p)}$ of $N^2 H_2(t)$ at $t=k,j,k-j$. Its valuation is at least $2e+d$. Every degree $m\ge3$ has valuation at least $me-v_p(m)\ge3e$ for $p\ge5$. By (2) and (3) the linear term has valuation at least $e+g+d$. Hence $V-1$ has valuation at least $\min(e+g+d,\,2e+d,\,3e)$, since the logarithm preserves the valuation of a principal unit.

The lower summand supplies at least $L=(e-f)_++2(e-g)_+$ powers of $p$ by (1) at level $M$. We have $d+L\ge e$ and $g+d+L\ge2e$. For the second inequality, if $g\le f$ then $d=g$ and $2g+2(e-g)_+\ge2e$. If $g>f$ use $f+(e-f)_+\ge e$ and $g+2(e-g)_+\ge e$. Thus the difference of the two summands is divisible by $p^{3e}$.

At $j=0$, $Q(0)=1$ and the first-order terms from $A(k-1)U(k)^2A(k)$ cancel exactly. The quadratic part has valuation at least $2e+f$ and the lower summand supplies $(e-f)_+$. This gives the same bound, including the equal zero terms when $k=N$. All product comparisons are multiplicative identities before reduction, so they apply even if a lower term vanishes.

We have proved that at each scaled $k$ its entire outer summand agrees with the one at $k/p$ modulo $p^{3e}$. The $k=0$ terms agree because $N$ and $M$ have the same parity. Together with the unit-index sum, this proves the theorem.

**Comparison of the scaled-index estimates.** The paragraph following (14) in the earlier full proof assigns the lower summand at least $2(r-1-s)$ powers of $p$, where $s=v_p(k/p)<r-1$. For $p=5$, $N=25$, $r=2$ and $k=5$, the lower summand is $5\cdot36\cdot21=3780$, with valuation $1$. The stated estimate calls for $2$. The upper summand is $6684709926354005081816280$, and its difference from $3780$ has valuation $6$, as (14) predicts. The fixed-$k$ argument above supplies the required precision by resolving the inner index $j$. [Earlier scaled-index paragraph](https://github.com/rbajaj5/a183068-supercongruence/blob/a1fb5ba98798d258d669a18dcc11bc4e4b425f69/related-results/A376466OrdinaryTower.md#L427-L430)

**Connection to equation (8b).** Let $S_N(k)$ be the entire $k$th summand of $B(N)$. The two-moment note defines $D_N(k)=((k-N)/N)S_N(k)$ for $1\le k\le N$, with $D_N(0)=(-1)^{N-1}$ and zero beyond the support. At scaled $k>0$ the rational multiplier agrees at the two levels, and its valuation is at least $-e$. The individual scaled congruence just proved therefore implies $D_N(k)\equiv D_M(k/p)\pmod{p^{2e}}$. At zero it follows from parity. This proves the earlier note's scaled kernel bound for every index.

[Sharp extension to the prime 3](a376466-ternary.md) · [Separate proof of the quadratic kernel identity](a376466-cartier.md) · [Independent check through index 3,125](check_a376466_high_levels.py)
