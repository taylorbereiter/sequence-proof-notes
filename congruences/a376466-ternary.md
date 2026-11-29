# The ternary supercongruence for A376466

Let $B$ be [OEIS A376466](https://oeis.org/A376466). For every positive multiple $N$ of 3, put $e=v_3(N)$. Then

$$
                      B(N)\equiv B(N/3)\pmod{3^{3e-1}}.
$$

The missing power is necessary. The source values give $B(3)-B(1)=9435-3=9432=3^2\cdot1048$. Bala's OEIS conjecture and the ordinary theorem stated in the August 2026 pull request both concern primes at least five. An exact-ID search of DataCite, OpenAlex and Zenodo and a GitHub issue search located no earlier claim of this ternary bound. Priority remains unverified. [August 2026 manuscript](https://github.com/rbajaj5/a183068-supercongruence/blob/a1fb5ba98798d258d669a18dcc11bc4e4b425f69/related-results/A376466OrdinaryTower.md)

Use the exact double-sum formula (1) and notation of the [ordinary proof](a376466-ordinary.md). All valuations below are 3-adic. Put $H_s(t)=\sum_{1\le u\le t,\,3\nmid u}u^{-s}$. For $3^b\mid t$ and $b\ge1$,

$$
              v(H_2(t))\ge b-1,\qquad v(H_1(t))\ge2b-1.
$$

Indeed, modulo $3^b$, multiplication by 2 permutes the units in each complete residue block. Thus $(4-1)H_2(t)\equiv0\pmod{3^b}$. Pairing $u$ with $t-u$ gives $2H_1(t)=t\sum 1/[u(t-u)]$, whose sum after $t$ is congruent to $-H_2(t)$ modulo $3^b$. At $b=0$, integrality suffices for both estimates. If $3\mid k,j$, $0<j\le k$, $f=v(k)$, $g=v(j)$, $d=\min(f,g)$, the translated interval satisfies

$$
              v\big(H_1(k)-H_1(k-j)\big)\ge g+d-1.
$$

For $g\le f$, both endpoints are multiples of $3^g$. For $g>f$, the translation in (3) gives $H_1(k)-H_1(k-j)\equiv H_1(j)-jH_2(k-j)\pmod{3^{2g}}$. The two preceding prefix estimates give the claim.

For a unit outer index $k$ and a unit inner index $j$, the summand still has valuation at least $3e$. For fixed $3\mid j$, including $j=0$, put $h=\min(e,v(j))$ with $v(0)=\infty$. The finite product difference (4) retains its bound $2(h-v(k))_+$. In the summation by parts of (5), the reciprocal prefix bounds at multiples of 3 each lose at most one power. The two sums hence have valuations at least $2h-1$ and $h-1$, respectively. Multiplying by the two prefactors gives valuations at least $e+2(e-h)+2h-1=3e-1$ and $2e+2(e-h)+h-1\ge3e-1$. For fixed $3\mid k$ and unit $j$, the second summation by parts similarly gives $v(\sum W_j/j^2)\ge\min(e,f)-1$. Restoring $N^2$ and the outer coefficient gives $2e+(e-f)_++\min(e,f)-1=3e-1$.

For $3\mid k,j$ with $j>0$, the same lower summand supplies $L=(e-f)_++2(e-g)_+$ powers of 3. The linear term of $\log V$ in (6) has valuation at least $e+g+d-1$ by the translated estimate. The quadratic term has valuation at least $2e+d-1$, since 2 is a unit. Every term of degree $m\ge3$ has valuation at least $me-v_3(m)\ge3e-1$. For the last inequality, $v_3(m)\le m-2$ for $m\ge3$, as follows from $3^{m-1}>m$. The 3-adic logarithm preserves the valuation of $V-1$ on $1+3\mathbb Z_3$. The inequalities $L+d\ge e$ and $L+g+d\ge2e$ from the ordinary proof give the required $3e-1$ for each scaled difference. At $j=0$, the linear term vanishes exactly, and the quadratic valuation $2e+f-1$ combines with $(e-f)_+\ge e-f$. The constant terms agree by parity. This proves the congruence. [Independent exact checks](check_a376466_ternary.py)
