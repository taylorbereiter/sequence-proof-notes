# Quadratic Cartier descent for the A376466 summand

Let $p$ be an odd prime, $N$ a positive multiple of $p$, $e=v_p(N)$, and $M=N/p$. For every integer $k\ge0$, the kernel $D$ of the public two-moment reduction satisfies

$$
D_N(k)\equiv D_M(\lfloor k/p\rfloor)\pmod{p^{2e}}.
$$

This proves the entire displayed (8) of Bajaj's two-moment reduction, including its scaled boundary (8b). An August 17, 2026 pull request already gave a recurrence argument for $p\ge5$. The argument below uses the row convolution and includes $p=3$. This lemma concerns the quadratic kernel. The cubic sequence theorem additionally requires a scaled-summand argument. [Bajaj's August proof, Lemma 2](https://github.com/rbajaj5/a183068-supercongruence/blob/a1fb5ba98798d258d669a18dcc11bc4e4b425f69/related-results/A376466OrdinaryTower.md)

For $t\ge0$, set

$$
A_N(t)=\prod_{i=1}^t(1-N/i)=(-1)^t\binom{N-1}{t},\quad
U_N(t)=\prod_{i=1}^t(1+N/i)=\binom{N+t}{t},\quad
Q_N(t)=\binom{N+t-1}{t}.
$$

The polynomials' coefficient convolution in (35) of the companion note gives, for $0\le k<N$,

$$
D_N(k)=(-1)^{N-1}A_N(k)U_N(k)^2\sum_{j=0}^k Q_N(j)^2 A_N(k-j).
$$

Both kernels in the theorem vanish if $k\ge N$. The outside signs agree because $p$ is odd. For $j>0$, $Q_N(j)=(N/j)U_N(j-1)$. A summand with $p\nmid j$ therefore vanishes modulo $p^{2e}$ on its own. [Bajaj's companion calculation, equation (35)](https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/A376AperyCompanionReduction.md)

For $j=pJ>0$ write $q=\lfloor k/p\rfloor$. In each of the products for $A_N(k),U_N(k),U_N(j-1),A_N(k-j)$, the indices divisible by $p$ yield the corresponding lower factors at $q,q,J-1,q-J$. The prefactor $N/j=M/J$ is the same. Thus each upper summand is exactly its lower summand times the product $R$ of the remaining unit-index factors. No division by the lower summand is required. Put $H(t)=\sum_{1\le i\le t,\ p\nmid i}1/i$. Multiplication and truncation to first order in $N$ yields

$$
R\equiv 1+N\big(H(k)-H(k-j)+2H(j)\big)\pmod{p^{2e}}.
$$

Indeed $A_N(k)$ contributes $-H(k)$, the two $U_N(k)$ factors contribute $2H(k)$, the two $U_N(j-1)$ factors contribute $2H(j)$ since $p\mid j$, and the last factor contributes $-H(k-j)$. Set $g=v_p(j)$. Every interval of $j$ consecutive integers contains whole sets of residues modulo $p^g$, with multiplicity $j/p^g$. Reducing its unit reciprocals modulo $p^g$ and pairing a unit with its negative gives sum zero. Both $H(k)-H(k-j)$ and $H(j)$ consequently belong to $p^g\mathbb Z_{(p)}$.

The lower summand is integral, and its $Q_M(J)^2$ factor has valuation at least $2\max(0,e-g)$. Its product with the linear error has valuation at least $e+g+2\max(0,e-g)\ge2e$. All higher-order terms already belong to $p^{2e}\mathbb Z_{(p)}$. At $j=0$, the surviving unit product comes from $A_N(k)^2U_N(k)^2$ and has zero linear term. The remaining upper indices $j=pJ$ pair with every lower $0\le J\le q$, which proves the claim.

[Exact checks against the original row](check_a376466_cartier.py)
